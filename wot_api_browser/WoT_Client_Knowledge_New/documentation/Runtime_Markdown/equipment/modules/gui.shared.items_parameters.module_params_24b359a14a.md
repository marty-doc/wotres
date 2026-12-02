# gui.shared.items_parameters.module_params

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.items_parameters.module_params
- **Objects:** 138
- **Updated:** 2026-12-02 11:17:03

## Objects

### gui.shared.items_parameters.module_params

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/items_parameters/module_params.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 77, 
  "attribute_names": [
    "AIMING_TIME_PROP_NAME", 
    "AUTOCANNON_SHOT_DISTANCE", 
    "AUTO_RELOAD_PROP_NAME", 
    "BURST_FIRE_RATE", 
    "ChassisParams", 
    "ChassisTypes", 
    "DAMAGE_PROP_NAME", 
    "DISPERSION_RADIUS_PROP_NAME", 
    "DUAL_ACCURACY_AFTER_SHOT_DISPERSION_ANGLE", 
    "DUAL_GUN_CHARGE_TIME", 
    "DUAL_GUN_RATE_TIME", 
    "EngineParams", 
    "GUARANTEED_STUN_DURATION_PROP_NAME", 
    "GUN_AUTO_RELOAD", 
    "GUN_AUTO_SHOOT", 
    "GUN_CAN_BE_AUTO_RELOAD", 
    "GUN_CAN_BE_AUTO_SHOOT", 
    "GUN_CAN_BE_DUAL_GUN", 
    "GUN_CAN_BE_TWIN_GUN", 
    "GUN_DUAL_GUN", 
    "GUN_TWIN_GUN", 
    "GunParams", 
    "IItemsCache", 
    "MAX_MUTABLE_DAMAGE_PROP_NAME", 
    "MIN_MUTABLE_DAMAGE_PROP_NAME", 
    "ONE_HUNDRED_PERCENTS", 
    "PIERCING_POWER_PROP_NAME", 
    "ParamsDictProxy", 
    "RELOAD_MAGAZINE_TIME_PROP_NAME", 
    "RELOAD_TIME_PROP_NAME", 
    "RELOAD_TIME_SECS_PROP_NAME", 
    "RadioParams", 
    "SHELLS_COUNT_PROP_NAME", 
    "SHELLS_PROP_NAME", 
    "SHELL_LOADING_TIME_PROP_NAME", 
    "SHELL_RELOADING_TIME_PROP_NAME", 
    "STUN_DURATION_PROP_NAME", 
    "TurretParams", 
    "VEHICLE_MODE", 
    "WeightedParam", 
    "absolute_import", 
    "calcGunParams", 
    "component_constants", 
    "decimal_round", 
    "dependency", 
    "division", 
    "formatCompatibles", 
    "g_paramsCache", 
    "getGunDescriptors", 
    "getHeatedAimingTime", 
    "getHeatedShotDispersion", 
    "getInstalledModuleVehicle", 
    "getLowChargeReloadTime", 
    "getLowChargeShotDispersion", 
    "getMaxSteeringLockAngle", 
    "getRocketAccelerationEnginePower", 
    "getShotsPerMinute", 
    "getTemperatureRateOfFire", 
    "getTurboshaftEnginePower", 
    "hasChassisMechanicBit", 
    "isDualAccuracy", 
    "isLowChargeShotGun", 
    "isOverheatedUnlimitedGun", 
    "isStunParamVisible", 
    "isTemperatureGun", 
    "isTwinGun", 
    "isUnlimitedClipGun", 
    "math", 
    "old_div", 
    "round_py2_style", 
    "round_py2_style_int"
  ]
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.module_params.AIMING_TIME_PROP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

aimingTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Aiming and Accuracy, User Interface

### gui.shared.items_parameters.module_params.AUTOCANNON_SHOT_DISTANCE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

400

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.module_params.AUTO_RELOAD_PROP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

autoReloadTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.module_params.BURST_FIRE_RATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

burstFireRate

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.module_params.ChassisParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "chassisRepairTime", 
    "hasAutoSiege", 
    "isWheeled", 
    "isWheeledOnSpotRotation", 
    "itemsCache", 
    "maxSteeringLockAngle", 
    "rotationSpeed"
  ], 
  "bases": [
    "gui.shared.items_parameters.base_params.WeightedParam"
  ]
}

**Additional Topics:** User Interface, Vehicle Physics and Movement

### gui.shared.items_parameters.module_params.ChassisParams.chassisRepairTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.ChassisParams"
}

**Additional Topics:** User Interface, Vehicle Physics and Movement

### gui.shared.items_parameters.module_params.ChassisParams.hasAutoSiege

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.ChassisParams"
}

**Additional Topics:** User Interface, Vehicle Physics and Movement

### gui.shared.items_parameters.module_params.ChassisParams.isWheeled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.ChassisParams"
}

**Additional Topics:** User Interface, Vehicle Physics and Movement

### gui.shared.items_parameters.module_params.ChassisParams.isWheeledOnSpotRotation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.ChassisParams"
}

**Additional Topics:** User Interface, Vehicle Physics and Movement

### gui.shared.items_parameters.module_params.ChassisParams.maxSteeringLockAngle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.ChassisParams"
}

**Additional Topics:** User Interface, Vehicle Physics and Movement

### gui.shared.items_parameters.module_params.ChassisParams.rotationSpeed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.ChassisParams"
}

**Additional Topics:** Vehicle Physics and Movement, User Interface

### gui.shared.items_parameters.module_params.ChassisTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "AUTO_SIEGE", 
    "DEFAULT", 
    "ON_SPOT_ROTATION_WHEELED", 
    "WHEELED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicle Physics and Movement

### gui.shared.items_parameters.module_params.DAMAGE_PROP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

damage

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Damage and Destruction, User Interface

### gui.shared.items_parameters.module_params.DISPERSION_RADIUS_PROP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

dispersionRadius

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Aiming and Accuracy, User Interface

### gui.shared.items_parameters.module_params.DUAL_ACCURACY_AFTER_SHOT_DISPERSION_ANGLE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

dualAccuracyAfterShotDispersionAngle

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Aiming and Accuracy, User Interface

### gui.shared.items_parameters.module_params.DUAL_GUN_CHARGE_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

chargeTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.module_params.DUAL_GUN_RATE_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

rateTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.module_params.EngineParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "enginePower", 
    "fireStartingChance", 
    "forwardMaxSpeed", 
    "rocketAccelerationEnginePower", 
    "turboshaftEnginePower"
  ], 
  "bases": [
    "gui.shared.items_parameters.base_params.WeightedParam"
  ]
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.module_params.EngineParams.enginePower

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.EngineParams"
}

**Additional Topics:** User Interface, Vehicle Physics and Movement

### gui.shared.items_parameters.module_params.EngineParams.fireStartingChance

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.EngineParams"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.module_params.EngineParams.forwardMaxSpeed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.EngineParams"
}

**Additional Topics:** User Interface, Vehicle Physics and Movement

### gui.shared.items_parameters.module_params.EngineParams.rocketAccelerationEnginePower

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.EngineParams"
}

**Additional Topics:** Vehicle Physics and Movement, User Interface

### gui.shared.items_parameters.module_params.EngineParams.turboshaftEnginePower

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.EngineParams"
}

**Additional Topics:** User Interface, Vehicle Physics and Movement

### gui.shared.items_parameters.module_params.GUARANTEED_STUN_DURATION_PROP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

guaranteedStunDuration

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.module_params.GUN_AUTO_RELOAD

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

6

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.module_params.GUN_AUTO_SHOOT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.module_params.GUN_CAN_BE_AUTO_RELOAD

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.module_params.GUN_CAN_BE_AUTO_SHOOT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

9

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.module_params.GUN_CAN_BE_DUAL_GUN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

7

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.module_params.GUN_CAN_BE_TWIN_GUN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

11

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.module_params.GUN_DUAL_GUN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

8

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.module_params.GUN_TWIN_GUN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

12

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.module_params.GunParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "_GUNS_WITH_HIDDEN_RELOAD_TIME", 
    "_GunParams__getVehicleGun", 
    "_GunParams__isSiegeModeDescr", 
    "_extractRawParams", 
    "_getCompatible", 
    "aimingTime", 
    "autoReloadTime", 
    "avgDamageList", 
    "avgDamagePerMinute", 
    "avgPiercingPower", 
    "burstCount", 
    "burstSize", 
    "burstTimeInterval", 
    "caliber", 
    "chargeTime", 
    "clipVehiclesCD", 
    "clipVehiclesCompatibles", 
    "compatibles", 
    "continuousDamagePerSecond", 
    "continuousShotsPerMinute", 
    "dispertionRadius", 
    "dualAccuracyAfterShotDispersionAngle", 
    "dualAccuracyCoolingDelay", 
    "getParamsDict", 
    "getReloadingType", 
    "maxAvgMutableDamageList", 
    "maxShotDistance", 
    "minAvgMutableDamageList", 
    "rateTime", 
    "reloadMagazineTime", 
    "reloadTime", 
    "reloadTimeSecs", 
    "reloadTimeSingleGun", 
    "reloadTimeTwinGun", 
    "shellLoadingTime", 
    "shellReloadingTime", 
    "shellsCompatibles", 
    "shellsCount", 
    "stunMaxDurationList", 
    "stunMinDurationList"
  ], 
  "bases": [
    "gui.shared.items_parameters.base_params.WeightedParam"
  ]
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.module_params.GunParams._GunParams__getVehicleGun

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.module_params.GunParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.module_params.GunParams._GunParams__isSiegeModeDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.module_params.GunParams"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.shared.items_parameters.module_params.GunParams._extractRawParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.module_params.GunParams"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.module_params.GunParams._getCompatible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.module_params.GunParams"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.module_params.GunParams.aimingTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.GunParams"
}

**Additional Topics:** Aiming and Accuracy, User Interface

### gui.shared.items_parameters.module_params.GunParams.autoReloadTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.GunParams"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.module_params.GunParams.avgDamageList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.GunParams"
}

**Additional Topics:** Damage and Destruction, User Interface

### gui.shared.items_parameters.module_params.GunParams.avgDamagePerMinute

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.GunParams"
}

**Additional Topics:** Damage and Destruction, User Interface

### gui.shared.items_parameters.module_params.GunParams.avgPiercingPower

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.GunParams"
}

**Additional Topics:** User Interface, Penetration and Ricochets

### gui.shared.items_parameters.module_params.GunParams.burstCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.GunParams"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.module_params.GunParams.burstSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.GunParams"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.module_params.GunParams.burstTimeInterval

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.GunParams"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.module_params.GunParams.caliber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.GunParams"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.module_params.GunParams.chargeTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.GunParams"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.module_params.GunParams.clipVehiclesCD

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.GunParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.module_params.GunParams.clipVehiclesCompatibles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.GunParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.module_params.GunParams.compatibles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.GunParams"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.module_params.GunParams.continuousDamagePerSecond

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.GunParams"
}

**Additional Topics:** Damage and Destruction, User Interface

### gui.shared.items_parameters.module_params.GunParams.continuousShotsPerMinute

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.GunParams"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.module_params.GunParams.dispertionRadius

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.GunParams"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.module_params.GunParams.dualAccuracyAfterShotDispersionAngle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.GunParams"
}

**Additional Topics:** Aiming and Accuracy, User Interface

### gui.shared.items_parameters.module_params.GunParams.dualAccuracyCoolingDelay

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.GunParams"
}

**Additional Topics:** Aiming and Accuracy, User Interface, Timers and Scheduling

### gui.shared.items_parameters.module_params.GunParams.getParamsDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.module_params.GunParams"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.module_params.GunParams.getReloadingType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.module_params.GunParams"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.module_params.GunParams.maxAvgMutableDamageList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.GunParams"
}

**Additional Topics:** Damage and Destruction, User Interface

### gui.shared.items_parameters.module_params.GunParams.maxShotDistance

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.GunParams"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.module_params.GunParams.minAvgMutableDamageList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.GunParams"
}

**Additional Topics:** Damage and Destruction, User Interface

### gui.shared.items_parameters.module_params.GunParams.rateTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.GunParams"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.module_params.GunParams.reloadMagazineTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.GunParams"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.module_params.GunParams.reloadTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.GunParams"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.module_params.GunParams.reloadTimeSecs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.GunParams"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.module_params.GunParams.reloadTimeSingleGun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.GunParams"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.module_params.GunParams.reloadTimeTwinGun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.GunParams"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.module_params.GunParams.shellLoadingTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.GunParams"
}

**Additional Topics:** Ballistics and Shells, User Interface

### gui.shared.items_parameters.module_params.GunParams.shellReloadingTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.GunParams"
}

**Additional Topics:** Ballistics and Shells, User Interface

### gui.shared.items_parameters.module_params.GunParams.shellsCompatibles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.GunParams"
}

**Additional Topics:** Ballistics and Shells, User Interface

### gui.shared.items_parameters.module_params.GunParams.shellsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.GunParams"
}

**Additional Topics:** Ballistics and Shells, User Interface

### gui.shared.items_parameters.module_params.GunParams.stunMaxDurationList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.GunParams"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.module_params.GunParams.stunMinDurationList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.GunParams"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.module_params.IItemsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.module_params.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.module_params.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.module_params.IItemsCache"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.module_params.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.module_params.IItemsCache"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.module_params.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.IItemsCache"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.module_params.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.module_params.IItemsCache"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.module_params.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.module_params.IItemsCache"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.module_params.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.shared.items_parameters.module_params.MAX_MUTABLE_DAMAGE_PROP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

maxMutableDamage

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Damage and Destruction, User Interface

### gui.shared.items_parameters.module_params.MIN_MUTABLE_DAMAGE_PROP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

minMutableDamage

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Damage and Destruction, User Interface

### gui.shared.items_parameters.module_params.ONE_HUNDRED_PERCENTS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

100

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.module_params.PIERCING_POWER_PROP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

piercingPower

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Penetration and Ricochets

### gui.shared.items_parameters.module_params.ParamsDictProxy

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_ParamsDictProxy__allAreLoaded", 
    "_ParamsDictProxy__cachedParams", 
    "_ParamsDictProxy__checkConditions", 
    "_ParamsDictProxy__conditions", 
    "_ParamsDictProxy__filteredByConditions", 
    "_ParamsDictProxy__loadAllValues", 
    "_ParamsDictProxy__paramsCalculator", 
    "_ParamsDictProxy__popped", 
    "get", 
    "items", 
    "iteritems", 
    "keys", 
    "pop", 
    "values"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.module_params.ParamsDictProxy._ParamsDictProxy__checkConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.module_params.ParamsDictProxy"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.module_params.ParamsDictProxy._ParamsDictProxy__loadAllValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.module_params.ParamsDictProxy"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.module_params.ParamsDictProxy.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.module_params.ParamsDictProxy"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.module_params.ParamsDictProxy.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.module_params.ParamsDictProxy"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.module_params.ParamsDictProxy.iteritems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.module_params.ParamsDictProxy"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.module_params.ParamsDictProxy.keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.module_params.ParamsDictProxy"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.module_params.ParamsDictProxy.pop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.module_params.ParamsDictProxy"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.module_params.ParamsDictProxy.values

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.module_params.ParamsDictProxy"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.module_params.RELOAD_MAGAZINE_TIME_PROP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

reloadMagazineTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.module_params.RELOAD_TIME_PROP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

reloadTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.module_params.RELOAD_TIME_SECS_PROP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

reloadTimeSecs

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.module_params.RadioParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "radioDistance"
  ], 
  "bases": [
    "gui.shared.items_parameters.base_params.WeightedParam"
  ]
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.module_params.RadioParams.radioDistance

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.RadioParams"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.module_params.SHELLS_COUNT_PROP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

shellsCount

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Ballistics and Shells, User Interface

### gui.shared.items_parameters.module_params.SHELLS_PROP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

shells

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Ballistics and Shells, User Interface

### gui.shared.items_parameters.module_params.SHELL_LOADING_TIME_PROP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

shellLoadingTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Ballistics and Shells, User Interface

### gui.shared.items_parameters.module_params.SHELL_RELOADING_TIME_PROP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

shellReloadingTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Ballistics and Shells, User Interface

### gui.shared.items_parameters.module_params.STUN_DURATION_PROP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

stunDuration

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.module_params.TurretParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_getCompatible", 
    "armor", 
    "circularVisionRadius", 
    "gunCompatibles", 
    "rotationSpeed"
  ], 
  "bases": [
    "gui.shared.items_parameters.base_params.WeightedParam"
  ]
}

**Additional Topics:** User Interface, Turrets and Guns

### gui.shared.items_parameters.module_params.TurretParams._getCompatible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.module_params.TurretParams"
}

**Additional Topics:** User Interface, Turrets and Guns

### gui.shared.items_parameters.module_params.TurretParams.armor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.TurretParams"
}

**Additional Topics:** Armor and Protection, User Interface, Turrets and Guns

### gui.shared.items_parameters.module_params.TurretParams.circularVisionRadius

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.TurretParams"
}

**Additional Topics:** User Interface, Turrets and Guns

### gui.shared.items_parameters.module_params.TurretParams.gunCompatibles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.TurretParams"
}

**Additional Topics:** User Interface, Turrets and Guns

### gui.shared.items_parameters.module_params.TurretParams.rotationSpeed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.TurretParams"
}

**Additional Topics:** User Interface, Turrets and Guns, Vehicle Physics and Movement

### gui.shared.items_parameters.module_params.VEHICLE_MODE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "DEFAULT", 
    "SIEGE"
  ], 
  "bases": []
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.shared.items_parameters.module_params.WeightedParam

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "weight"
  ], 
  "bases": [
    "gui.shared.items_parameters.base_params.CompatibleParams"
  ]
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.module_params.WeightedParam.weight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.module_params.WeightedParam"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.module_params.calcGunParams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (gunDescr, descriptors)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.module_params.decimal_round

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.module_params.formatCompatibles

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name, collection)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.module_params.getGunDescriptors

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (gunDescr, vehicleDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Python API and Object Model, XML and Game Configuration

### gui.shared.items_parameters.module_params.getHeatedAimingTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (aimingTime, descr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Aiming and Accuracy, User Interface

### gui.shared.items_parameters.module_params.getHeatedShotDispersion

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (shotDispersion, descr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Aiming and Accuracy, User Interface

### gui.shared.items_parameters.module_params.getInstalledModuleVehicle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescr, itemDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.module_params.getLowChargeReloadTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehDescr, baseReloadSpeed)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.module_params.getLowChargeShotDispersion

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehDescr, originalShotDisp)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Aiming and Accuracy, User Interface

### gui.shared.items_parameters.module_params.getMaxSteeringLockAngle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (axleSteeringLockAngles)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.module_params.getRocketAccelerationEnginePower

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescr, value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Physics and Movement, User Interface

### gui.shared.items_parameters.module_params.getShotsPerMinute

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.module_params.getTemperatureRateOfFire

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.module_params.getTurboshaftEnginePower

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescr, _)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicle Physics and Movement

### gui.shared.items_parameters.module_params.hasChassisMechanicBit

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (mask, mechanic)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicle Physics and Movement

### gui.shared.items_parameters.module_params.isDualAccuracy

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (gun)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Aiming and Accuracy, User Interface

### gui.shared.items_parameters.module_params.isLowChargeShotGun

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (descr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.module_params.isOverheatedUnlimitedGun

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (descr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.module_params.isStunParamVisible

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (shellDict)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.module_params.isTemperatureGun

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (descr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.module_params.isTwinGun

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (gun)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.module_params.isUnlimitedClipGun

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (gun)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.module_params.old_div

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (a, b)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.module_params.round_py2_style

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, User Interface

### gui.shared.items_parameters.module_params.round_py2_style_int

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, User Interface

## Relationships

- gui.shared.items_parameters.module_params.TurretParams - **INHERITS** -> gui.shared.items_parameters.base_params.WeightedParam (Runtime class __bases__)
- gui.shared.items_parameters.module_params.TurretParams - **DECLARES_METHOD** -> gui.shared.items_parameters.module_params.TurretParams._getCompatible (Runtime class dictionary)
- gui.shared.items_parameters.module_params.TurretParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.module_params.TurretParams.gunCompatibles (Runtime property descriptor)
- gui.shared.items_parameters.module_params.TurretParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.module_params.TurretParams.armor (Runtime property descriptor)
- gui.shared.items_parameters.module_params.TurretParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.module_params.TurretParams.circularVisionRadius (Runtime property descriptor)
- gui.shared.items_parameters.module_params.TurretParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.module_params.TurretParams.rotationSpeed (Runtime property descriptor)
- gui.shared.items_parameters.module_params.EngineParams - **INHERITS** -> gui.shared.items_parameters.base_params.WeightedParam (Runtime class __bases__)
- gui.shared.items_parameters.module_params.EngineParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.module_params.EngineParams.turboshaftEnginePower (Runtime property descriptor)
- gui.shared.items_parameters.module_params.EngineParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.module_params.EngineParams.fireStartingChance (Runtime property descriptor)
- gui.shared.items_parameters.module_params.EngineParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.module_params.EngineParams.rocketAccelerationEnginePower (Runtime property descriptor)
- gui.shared.items_parameters.module_params.EngineParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.module_params.EngineParams.enginePower (Runtime property descriptor)
- gui.shared.items_parameters.module_params.EngineParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.module_params.EngineParams.forwardMaxSpeed (Runtime property descriptor)
- gui.shared.items_parameters.module_params.ParamsDictProxy - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.module_params.ParamsDictProxy - **DECLARES_METHOD** -> gui.shared.items_parameters.module_params.ParamsDictProxy.keys (Runtime class dictionary)
- gui.shared.items_parameters.module_params.ParamsDictProxy - **DECLARES_METHOD** -> gui.shared.items_parameters.module_params.ParamsDictProxy.items (Runtime class dictionary)
- gui.shared.items_parameters.module_params.ParamsDictProxy - **DECLARES_METHOD** -> gui.shared.items_parameters.module_params.ParamsDictProxy.get (Runtime class dictionary)
- gui.shared.items_parameters.module_params.ParamsDictProxy - **DECLARES_METHOD** -> gui.shared.items_parameters.module_params.ParamsDictProxy._ParamsDictProxy__checkConditions (Runtime class dictionary)
- gui.shared.items_parameters.module_params.ParamsDictProxy - **DECLARES_METHOD** -> gui.shared.items_parameters.module_params.ParamsDictProxy.pop (Runtime class dictionary)
- gui.shared.items_parameters.module_params.ParamsDictProxy - **DECLARES_METHOD** -> gui.shared.items_parameters.module_params.ParamsDictProxy.values (Runtime class dictionary)
- gui.shared.items_parameters.module_params.ParamsDictProxy - **DECLARES_METHOD** -> gui.shared.items_parameters.module_params.ParamsDictProxy.iteritems (Runtime class dictionary)
- gui.shared.items_parameters.module_params.ParamsDictProxy - **DECLARES_METHOD** -> gui.shared.items_parameters.module_params.ParamsDictProxy._ParamsDictProxy__loadAllValues (Runtime class dictionary)
- gui.shared.items_parameters.module_params.GunParams - **INHERITS** -> gui.shared.items_parameters.base_params.WeightedParam (Runtime class __bases__)
- gui.shared.items_parameters.module_params.GunParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.module_params.GunParams.stunMaxDurationList (Runtime property descriptor)
- gui.shared.items_parameters.module_params.GunParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.module_params.GunParams.burstSize (Runtime property descriptor)
- gui.shared.items_parameters.module_params.GunParams - **DECLARES_METHOD** -> gui.shared.items_parameters.module_params.GunParams._getCompatible (Runtime class dictionary)
- gui.shared.items_parameters.module_params.GunParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.module_params.GunParams.aimingTime (Runtime property descriptor)
- gui.shared.items_parameters.module_params.GunParams - **DECLARES_METHOD** -> gui.shared.items_parameters.module_params.GunParams._GunParams__getVehicleGun (Runtime class dictionary)
- gui.shared.items_parameters.module_params.GunParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.module_params.GunParams.avgDamagePerMinute (Runtime property descriptor)
- gui.shared.items_parameters.module_params.GunParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.module_params.GunParams.shellsCompatibles (Runtime property descriptor)
- gui.shared.items_parameters.module_params.GunParams - **DECLARES_METHOD** -> gui.shared.items_parameters.module_params.GunParams._extractRawParams (Runtime class dictionary)
- gui.shared.items_parameters.module_params.GunParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.module_params.GunParams.compatibles (Runtime property descriptor)
- gui.shared.items_parameters.module_params.GunParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.module_params.GunParams.minAvgMutableDamageList (Runtime property descriptor)
- gui.shared.items_parameters.module_params.GunParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.module_params.GunParams.dispertionRadius (Runtime property descriptor)
- gui.shared.items_parameters.module_params.GunParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.module_params.GunParams.reloadTime (Runtime property descriptor)
- gui.shared.items_parameters.module_params.GunParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.module_params.GunParams.avgDamageList (Runtime property descriptor)
- gui.shared.items_parameters.module_params.GunParams - **DECLARES_METHOD** -> gui.shared.items_parameters.module_params.GunParams._GunParams__isSiegeModeDescr (Runtime class dictionary)
- gui.shared.items_parameters.module_params.GunParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.module_params.GunParams.reloadTimeSecs (Runtime property descriptor)
- gui.shared.items_parameters.module_params.GunParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.module_params.GunParams.reloadTimeTwinGun (Runtime property descriptor)
- gui.shared.items_parameters.module_params.GunParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.module_params.GunParams.dualAccuracyCoolingDelay (Runtime property descriptor)
- gui.shared.items_parameters.module_params.GunParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.module_params.GunParams.dualAccuracyAfterShotDispersionAngle (Runtime property descriptor)
- gui.shared.items_parameters.module_params.GunParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.module_params.GunParams.burstCount (Runtime property descriptor)
- gui.shared.items_parameters.module_params.GunParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.module_params.GunParams.caliber (Runtime property descriptor)
- gui.shared.items_parameters.module_params.GunParams - **DECLARES_METHOD** -> gui.shared.items_parameters.module_params.GunParams.getParamsDict (Runtime class dictionary)
- gui.shared.items_parameters.module_params.GunParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.module_params.GunParams.shellsCount (Runtime property descriptor)
- gui.shared.items_parameters.module_params.GunParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.module_params.GunParams.reloadTimeSingleGun (Runtime property descriptor)
- gui.shared.items_parameters.module_params.GunParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.module_params.GunParams.clipVehiclesCompatibles (Runtime property descriptor)
- gui.shared.items_parameters.module_params.GunParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.module_params.GunParams.autoReloadTime (Runtime property descriptor)
- gui.shared.items_parameters.module_params.GunParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.module_params.GunParams.maxAvgMutableDamageList (Runtime property descriptor)
- gui.shared.items_parameters.module_params.GunParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.module_params.GunParams.chargeTime (Runtime property descriptor)
- gui.shared.items_parameters.module_params.GunParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.module_params.GunParams.continuousDamagePerSecond (Runtime property descriptor)
- gui.shared.items_parameters.module_params.GunParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.module_params.GunParams.stunMinDurationList (Runtime property descriptor)
- gui.shared.items_parameters.module_params.GunParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.module_params.GunParams.shellLoadingTime (Runtime property descriptor)
- gui.shared.items_parameters.module_params.GunParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.module_params.GunParams.rateTime (Runtime property descriptor)
- gui.shared.items_parameters.module_params.GunParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.module_params.GunParams.shellReloadingTime (Runtime property descriptor)
- gui.shared.items_parameters.module_params.GunParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.module_params.GunParams.burstTimeInterval (Runtime property descriptor)
- gui.shared.items_parameters.module_params.GunParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.module_params.GunParams.reloadMagazineTime (Runtime property descriptor)
- gui.shared.items_parameters.module_params.GunParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.module_params.GunParams.maxShotDistance (Runtime property descriptor)
- gui.shared.items_parameters.module_params.GunParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.module_params.GunParams.clipVehiclesCD (Runtime property descriptor)
- gui.shared.items_parameters.module_params.GunParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.module_params.GunParams.continuousShotsPerMinute (Runtime property descriptor)
- gui.shared.items_parameters.module_params.GunParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.module_params.GunParams.avgPiercingPower (Runtime property descriptor)
- gui.shared.items_parameters.module_params.GunParams - **DECLARES_METHOD** -> gui.shared.items_parameters.module_params.GunParams.getReloadingType (Runtime class dictionary)
- gui.shared.items_parameters.module_params.RadioParams - **INHERITS** -> gui.shared.items_parameters.base_params.WeightedParam (Runtime class __bases__)
- gui.shared.items_parameters.module_params.RadioParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.module_params.RadioParams.radioDistance (Runtime property descriptor)
- gui.shared.items_parameters.module_params.ChassisParams - **INHERITS** -> gui.shared.items_parameters.base_params.WeightedParam (Runtime class __bases__)
- gui.shared.items_parameters.module_params.ChassisParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.module_params.ChassisParams.chassisRepairTime (Runtime property descriptor)
- gui.shared.items_parameters.module_params.ChassisParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.module_params.ChassisParams.hasAutoSiege (Runtime property descriptor)
- gui.shared.items_parameters.module_params.ChassisParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.module_params.ChassisParams.rotationSpeed (Runtime property descriptor)
- gui.shared.items_parameters.module_params.ChassisParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.module_params.ChassisParams.isWheeledOnSpotRotation (Runtime property descriptor)
- gui.shared.items_parameters.module_params.ChassisParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.module_params.ChassisParams.isWheeled (Runtime property descriptor)
- gui.shared.items_parameters.module_params.ChassisParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.module_params.ChassisParams.maxSteeringLockAngle (Runtime property descriptor)
- gui.shared.items_parameters.module_params - **IMPORTS** -> math (Runtime module namespace reference)
- gui.shared.items_parameters.module_params.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.items_parameters.module_params.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.items_parameters.module_params.IItemsCache.waitForSync (Runtime property descriptor)
- gui.shared.items_parameters.module_params.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.items_parameters.module_params.IItemsCache.items (Runtime property descriptor)
- gui.shared.items_parameters.module_params.IItemsCache - **DECLARES_PROPERTY** -> gui.shared.items_parameters.module_params.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.shared.items_parameters.module_params.IItemsCache - **DECLARES_METHOD** -> gui.shared.items_parameters.module_params.IItemsCache.update (Runtime class dictionary)
- gui.shared.items_parameters.module_params.IItemsCache - **DECLARES_METHOD** -> gui.shared.items_parameters.module_params.IItemsCache.fini (Runtime class dictionary)
- gui.shared.items_parameters.module_params.IItemsCache - **DECLARES_METHOD** -> gui.shared.items_parameters.module_params.IItemsCache.init (Runtime class dictionary)
- gui.shared.items_parameters.module_params.IItemsCache - **DECLARES_METHOD** -> gui.shared.items_parameters.module_params.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.shared.items_parameters.module_params.WeightedParam - **INHERITS** -> gui.shared.items_parameters.base_params.CompatibleParams (Runtime class __bases__)
- gui.shared.items_parameters.module_params.WeightedParam - **DECLARES_PROPERTY** -> gui.shared.items_parameters.module_params.WeightedParam.weight (Runtime property descriptor)
- gui.shared.items_parameters.module_params.ChassisTypes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.module_params - **IMPORTS** -> items.components.component_constants (Runtime module namespace reference)
- gui.shared.items_parameters.module_params - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)