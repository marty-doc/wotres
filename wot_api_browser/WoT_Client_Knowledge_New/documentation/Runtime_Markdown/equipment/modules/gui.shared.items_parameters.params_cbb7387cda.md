# gui.shared.items_parameters.params

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.items_parameters.params
- **Objects:** 290
- **Updated:** 2026-12-02 11:17:04

## Objects

### gui.shared.items_parameters.params

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/items_parameters/params.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 122, 
  "attribute_names": [
    "ACTION_TYPES", 
    "AUTO_RELOAD_PROP_NAME", 
    "AUTO_SHOOT_CLIP_FIRE_RATE", 
    "BURST_FIRE_RATE", 
    "BigWorld", 
    "BonusTypes", 
    "CHASSIS_REPAIR_TIME", 
    "DUAL_ACCURACY_COOLING_DELAY", 
    "DUAL_GUN_CHARGE_TIME", 
    "EXTRAS_CAMOUFLAGE", 
    "EquipmentParams", 
    "HIDDEN_PARAM_DEFAULTS", 
    "ITEM_TYPES", 
    "Iterable", 
    "KPI", 
    "LOG_DEBUG", 
    "MAX_ART_NOTIFICATION_DELAY_PERK_VAL", 
    "MAX_DAMAGED_MODULES_DETECTION_PERK_VAL", 
    "MAX_STEERING_LOCK_ANGLE", 
    "MAX_VISION_RADIUS", 
    "METERS_PER_SECOND_TO_KILOMETERS_PER_HOUR", 
    "MIN_RELATIVE_VALUE", 
    "MIN_VISION_RADIUS", 
    "ONE_HUNDRED_PERCENTS", 
    "OptionalDeviceParams", 
    "PARAM_STATE", 
    "PIERCING_DISTANCES", 
    "ParameterBase", 
    "ParamsDictProxy", 
    "RELOAD_TIME_PROP_NAME", 
    "ROCKET_ACCELERATION_ENGINE_POWER", 
    "ROCKET_ACCELERATION_REUSE_AND_DURATION", 
    "ROCKET_ACCELERATION_SPEED_LIMITS", 
    "SHELL_LOADING_TIME_PROP_NAME", 
    "SHELL_TYPES", 
    "Sequence", 
    "SoftException", 
    "TEMPERATURE_AVG_DAMAGE_PER_MINUTE", 
    "TEMPERATURE_RELOAD_TIME", 
    "TURBOSHAFT_ENGINE_POWER", 
    "TURBOSHAFT_INVISIBILITY_MOVING_FACTOR", 
    "TURBOSHAFT_INVISIBILITY_STILL_FACTOR", 
    "TURBOSHAFT_SPEED_MODE_SPEED", 
    "TURBOSHAFT_SWITCH_OFF_TIME", 
    "TURBOSHAFT_SWITCH_ON_TIME", 
    "TURBOSHAFT_SWITCH_TIME", 
    "TWIN_GUN_SWITCH_FIRE_MODE_TIME", 
    "TWIN_GUN_TOP_SPEED", 
    "VehicleMechanicKeys", 
    "VehicleParams", 
    "WHEELED_SPEED_MODE_SPEED", 
    "WHEELED_SWITCH_OFF_TIME", 
    "WHEELED_SWITCH_ON_TIME", 
    "WHEELED_SWITCH_TIME", 
    "WeightedParam", 
    "_DO_TTC_LOG", 
    "_FACTOR_TO_SKILL_PENALTY_MAP", 
    "_Invisibility", 
    "_PenaltyInfo", 
    "_Weight", 
    "_processExtraBonuses", 
    "_timesToSecs", 
    "_universalSum", 
    "absolute_import", 
    "ceil", 
    "component_constants", 
    "computeDamageAtDist", 
    "computePiercingPowerAtDist", 
    "copy", 
    "crewMemberRealSkillLevel", 
    "decimal_round", 
    "division", 
    "findFirst", 
    "first", 
    "floor", 
    "functions", 
    "g_paramsCache", 
    "getClientCoolingDelay", 
    "getClientShotDispersion", 
    "getHeatedAimingTime", 
    "getMaxSteeringLockAngle", 
    "getMechanicsReloadDelay", 
    "getOptionalDeviceWeight", 
    "getRocketAccelerationEnginePower", 
    "getRocketAccelerationKpiFactors", 
    "getShotsPerMinute", 
    "getTemperatureRateOfFire", 
    "getTurboshaftEnginePower", 
    "getTypeInfoByIndex", 
    "hasVehicleDescrMechanic", 
    "isAutoReloadGun", 
    "isDualGun", 
    "isOverheatedUnlimitedGun", 
    "isSkillLearnt", 
    "isStunParamVisible", 
    "isTemperatureGun", 
    "isTwinGun", 
    "isUnlimitedClipGun", 
    "items_utils", 
    "iteritems", 
    "itervalues", 
    "lmap", 
    "lzip", 
    "map", 
    "math", 
    "namedtuple", 
    "old_div", 
    "operator", 
    "rateParameterState", 
    "round_py2_style", 
    "round_py2_style_int", 
    "tankmen", 
    "time_utils", 
    "typing", 
    "zip", 
    "zip_longest"
  ]
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.ACTION_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "BIT_PACK", 
    "FEATURE", 
    "MODIFICATION", 
    "PAIR_MODIFICATION"
  ], 
  "bases": []
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.AUTO_RELOAD_PROP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

autoReloadTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.AUTO_SHOOT_CLIP_FIRE_RATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

autoShootClipFireRate

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.BURST_FIRE_RATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

burstFireRate

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.BonusTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BASE_MODIFICATION", 
    "BATTLE_BOOSTER", 
    "EQUIPMENT", 
    "EXTRA", 
    "OPTIONAL_DEVICE", 
    "PAIR_MODIFICATION", 
    "PERK", 
    "POSSIBLE", 
    "ROLE", 
    "SKILL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.CHASSIS_REPAIR_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

chassisRepairTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Vehicle Physics and Movement

### gui.shared.items_parameters.params.DUAL_ACCURACY_COOLING_DELAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

dualAccuracyCoolingDelay

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Aiming and Accuracy, User Interface, Timers and Scheduling

### gui.shared.items_parameters.params.DUAL_GUN_CHARGE_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

chargeTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.EXTRAS_CAMOUFLAGE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

camouflageExtras

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Vehicle Customization, Detection and Visibility, User Interface

### gui.shared.items_parameters.params.EquipmentParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "equipmentType", 
    "getParamsDict", 
    "nations"
  ], 
  "bases": [
    "gui.shared.items_parameters.base_params.ParameterBase"
  ]
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.EquipmentParams.equipmentType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.EquipmentParams"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.EquipmentParams.getParamsDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params.EquipmentParams"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.EquipmentParams.nations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.EquipmentParams"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.ITEM_TYPES

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "shell", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "pet", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleChassis", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "optionalDevice", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleRadio", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "customizationItem", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleEngine", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "equipment", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleTurret", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleGun", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleFuelTank", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicle", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewBook", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "tankman", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewSkin", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "items.ITEM_TYPES"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.Iterable

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.KPI

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "Name", 
    "Type", 
    "_KPI__isDebuff", 
    "_KPI__isSituational", 
    "_KPI__name", 
    "_KPI__specValue", 
    "_KPI__type", 
    "_KPI__value", 
    "_KPI__vehicleTypes", 
    "getDescriptionR", 
    "getLongDescriptionR", 
    "isDebuff", 
    "isPositive", 
    "name", 
    "situational", 
    "specValue", 
    "type", 
    "value", 
    "vehicleTypes"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.KPI.Name

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params.KPI"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.KPI.Type

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params.KPI"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.KPI.getDescriptionR

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params.KPI"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.KPI.getLongDescriptionR

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params.KPI"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.KPI.isDebuff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.KPI"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.KPI.isPositive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.KPI"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.KPI.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.KPI"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.KPI.situational

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.KPI"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.KPI.specValue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.KPI"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.KPI.type

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.KPI"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.KPI.value

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.KPI"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.KPI.vehicleTypes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.KPI"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.shared.items_parameters.params.MAX_ART_NOTIFICATION_DELAY_PERK_VAL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Crew and Skills, User Interface, Social Features and Communication, Timers and Scheduling

### gui.shared.items_parameters.params.MAX_DAMAGED_MODULES_DETECTION_PERK_VAL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-4

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, Detection and Visibility, User Interface

### gui.shared.items_parameters.params.MAX_STEERING_LOCK_ANGLE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

maxSteeringLockAngle

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.MAX_VISION_RADIUS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

500

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.METERS_PER_SECOND_TO_KILOMETERS_PER_HOUR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3.6

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.MIN_RELATIVE_VALUE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.MIN_VISION_RADIUS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

150

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.ONE_HUNDRED_PERCENTS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

100

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.OptionalDeviceParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getCompatible", 
    "nations", 
    "weight"
  ], 
  "bases": [
    "gui.shared.items_parameters.base_params.WeightedParam"
  ]
}

### gui.shared.items_parameters.params.OptionalDeviceParams._getCompatible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params.OptionalDeviceParams"
}

### gui.shared.items_parameters.params.OptionalDeviceParams.nations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.OptionalDeviceParams"
}

### gui.shared.items_parameters.params.OptionalDeviceParams.weight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.OptionalDeviceParams"
}

### gui.shared.items_parameters.params.PARAM_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "BETTER", 
    "NORMAL", 
    "NOT_APPLICABLE", 
    "SITUATIONAL", 
    "WORSE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.ParameterBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_extractRawParams", 
    "_getCompatible", 
    "_getPrecachedInfo", 
    "_getRawParams", 
    "getAllDataDict", 
    "getParamsDict"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.ParameterBase._extractRawParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params.ParameterBase"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.ParameterBase._getCompatible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params.ParameterBase"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.ParameterBase._getPrecachedInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params.ParameterBase"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.ParameterBase._getRawParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params.ParameterBase"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.ParameterBase.getAllDataDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params.ParameterBase"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.ParameterBase.getParamsDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params.ParameterBase"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.ParamsDictProxy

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

### gui.shared.items_parameters.params.ParamsDictProxy._ParamsDictProxy__checkConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params.ParamsDictProxy"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.ParamsDictProxy._ParamsDictProxy__loadAllValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params.ParamsDictProxy"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.ParamsDictProxy.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params.ParamsDictProxy"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.ParamsDictProxy.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params.ParamsDictProxy"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.ParamsDictProxy.iteritems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params.ParamsDictProxy"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.ParamsDictProxy.keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params.ParamsDictProxy"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.ParamsDictProxy.pop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params.ParamsDictProxy"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.ParamsDictProxy.values

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params.ParamsDictProxy"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.RELOAD_TIME_PROP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

reloadTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.ROCKET_ACCELERATION_ENGINE_POWER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

rocketAccelerationEnginePower

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Vehicle Physics and Movement

### gui.shared.items_parameters.params.ROCKET_ACCELERATION_REUSE_AND_DURATION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

rocketAccelerationReuseAndDuration

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Vehicle Physics and Movement

### gui.shared.items_parameters.params.ROCKET_ACCELERATION_SPEED_LIMITS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

rocketAccelerationSpeedLimits

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Vehicle Physics and Movement, User Interface

### gui.shared.items_parameters.params.SHELL_LOADING_TIME_PROP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

shellLoadingTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Ballistics and Shells, User Interface

### gui.shared.items_parameters.params.SHELL_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ARMOR_PIERCING", 
    "ARMOR_PIERCING_CR", 
    "ARMOR_PIERCING_HE", 
    "HIGH_EXPLOSIVE", 
    "HIGH_EXPLOSIVE_LEGACY_NO_STUN", 
    "HIGH_EXPLOSIVE_LEGACY_STUN", 
    "HIGH_EXPLOSIVE_MODERN", 
    "HOLLOW_CHARGE", 
    "IMPROVED_POSTFIX", 
    "SMOKE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Ballistics and Shells, User Interface

### gui.shared.items_parameters.params.Sequence

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "count", 
    "index"
  ], 
  "bases": [
    "_abcoll.Sized", 
    "_abcoll.Iterable", 
    "_abcoll.Container"
  ]
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.Sequence.count

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params.Sequence"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.Sequence.index

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params.Sequence"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.SoftException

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

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.shared.items_parameters.params.TEMPERATURE_AVG_DAMAGE_PER_MINUTE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

temperatureAvgDamagePerMinute

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Damage and Destruction, User Interface

### gui.shared.items_parameters.params.TEMPERATURE_RELOAD_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

temperatureReloadTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.TURBOSHAFT_ENGINE_POWER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

turboshaftEnginePower

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.TURBOSHAFT_INVISIBILITY_MOVING_FACTOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

turboshaftInvisibilityMovingFactor

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Detection and Visibility, User Interface

### gui.shared.items_parameters.params.TURBOSHAFT_INVISIBILITY_STILL_FACTOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

turboshaftInvisibilityStillFactor

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Detection and Visibility, User Interface

### gui.shared.items_parameters.params.TURBOSHAFT_SPEED_MODE_SPEED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

turboshaftSpeedModeSpeed

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicle Physics and Movement

### gui.shared.items_parameters.params.TURBOSHAFT_SWITCH_OFF_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

turboshaftSwitchOffTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.TURBOSHAFT_SWITCH_ON_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

turboshaftSwitchOnTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.TURBOSHAFT_SWITCH_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

turboshaftSwitchTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.TWIN_GUN_SWITCH_FIRE_MODE_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

twinGunSwitchFireModeTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.shared.items_parameters.params.TWIN_GUN_TOP_SPEED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

twinGunTopSpeed

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Vehicle Physics and Movement

### gui.shared.items_parameters.params.VehicleMechanicKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 49, 
  "attribute_names": [
    "ACCURACY_STACKS", 
    "AUTORELOADER_SURGE", 
    "AUTO_LOADER_GUN", 
    "AUTO_LOADER_GUN_BOOST", 
    "AUTO_SHOOT_GUN", 
    "AUXILIARY_ROCKET_LAUNCHER", 
    "BATTLE_FURY", 
    "BUSTLE_FEED", 
    "CHARGEABLE_BURST", 
    "CHARGE_SHOT", 
    "COMBAT_THROTTLE", 
    "CONCENTRATION_MODE", 
    "CREST_MOVING", 
    "DAMAGE_MUTABLE", 
    "DUAL_ACCURACY", 
    "DUAL_GUN", 
    "EXTRA_SHOT_CLIP", 
    "HEATING_ZONES_GUN", 
    "HYDRAULIC_CHASSIS", 
    "HYDRAULIC_WHEELED_CHASSIS", 
    "IMPROVED_RAMMING", 
    "LOW_CHARGE_SHOT", 
    "MAGAZINE_GUN", 
    "OVERHEAT_GUN", 
    "OVERHEAT_STACKS", 
    "PILLBOX_SIEGE_MODE", 
    "POWER_MODE", 
    "PROPELLANT_GUN", 
    "RECHARGEABLE_NITRO", 
    "ROCKET_ACCELERATION", 
    "SHELL_CALIBRATION", 
    "SHELL_PARAMS_SWITCHER", 
    "SIEGE_MODE", 
    "SIGHT_POINTER", 
    "STAGED_JET_BOOSTERS", 
    "STANCE_DANCE", 
    "STATIONARY_RELOAD", 
    "STUN", 
    "SUPPORT_WEAPON", 
    "TARGET_DESIGNATOR", 
    "TEMPERATURE_GUN", 
    "TRACK_WITHIN_TRACK", 
    "TURBOSHAFT_ENGINE", 
    "TWIN_GUN", 
    "WHEELED_DASH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 139, 
  "attribute_names": [
    "_VehicleParams__adjustmentCoefficient", 
    "_VehicleParams__calcClipFireRate", 
    "_VehicleParams__calcClipFireRateSituational", 
    "_VehicleParams__calcParamWithSkillFactorAmp", 
    "_VehicleParams__calcRealChassisRepairTime", 
    "_VehicleParams__calcReloadTime", 
    "_VehicleParams__calculateCircularVisionRadius", 
    "_VehicleParams__calculateDamageOrPiercingRandom", 
    "_VehicleParams__currentShot", 
    "_VehicleParams__getChassisPhysics", 
    "_VehicleParams__getEnginePhysics", 
    "_VehicleParams__getEnginePower", 
    "_VehicleParams__getFactorValueFromSkill", 
    "_VehicleParams__getGunYawLimits", 
    "_VehicleParams__getInvisibilityValues", 
    "_VehicleParams__getKpiValueFromSkillConfig", 
    "_VehicleParams__getPitchLimitsValues", 
    "_VehicleParams__getRealSpeedLimit", 
    "_VehicleParams__getSwitchOffTime", 
    "_VehicleParams__getSwitchOnTime", 
    "_VehicleParams__getTerrainResistanceFactors", 
    "_VehicleParams__hasAutoReload", 
    "_VehicleParams__hasBurst", 
    "_VehicleParams__hasClipGun", 
    "_VehicleParams__hasDualGun", 
    "_VehicleParams__hasHydraulicSiegeMode", 
    "_VehicleParams__hasTurboshaftSwitchMode", 
    "_VehicleParams__hasTurret", 
    "_VehicleParams__hasTwinGun", 
    "_VehicleParams__hasUnlimitedClipGun", 
    "_VehicleParams__hasUnsupportedSwitchMode", 
    "_VehicleParams__hasVehicleMechanic", 
    "_VehicleParams__hasWheeledSwitchMode", 
    "_VehicleParams__mapGrounds", 
    "_VehicleParams__shotDispersionAngle", 
    "_VehicleParams__speedLimits", 
    "_getVehicleDescriptor", 
    "aimingTime", 
    "aimingTimeSituational", 
    "artNotificationDelayFactor", 
    "artNotificationDelayFactorSituational", 
    "autoReloadTime", 
    "autoReloadTimeSituational", 
    "autoShootClipFireRate", 
    "autoShootClipFireRateSituational", 
    "avgDamage", 
    "avgDamagePerMinute", 
    "avgDamagePerMinuteSituational", 
    "avgDamagePerSecond", 
    "avgPiercingPower", 
    "burstFireRate", 
    "chargeTime", 
    "chassisRepairTime", 
    "chassisRepairTimeSituational", 
    "chassisRotationSpeed", 
    "circularVisionRadius", 
    "circularVisionRadiusSituational", 
    "clipFireRate", 
    "clipFireRateSituational", 
    "continuousShotsPerMinute", 
    "damage", 
    "damagedModulesDetectionTime", 
    "damagedModulesDetectionTimeSituational", 
    "dualAccuracyAfterShotDispersionAngle", 
    "dualAccuracyCoolingDelay", 
    "enginePower", 
    "enginePowerPerTon", 
    "explosionRadius", 
    "fireExtinguishingRate", 
    "getAllDataDict", 
    "getBonuses", 
    "getParamsDict", 
    "getPenalties", 
    "gunYawLimits", 
    "hullArmor", 
    "invisibilityFactorAtShot", 
    "invisibilityMovingFactor", 
    "invisibilityStillFactor", 
    "maxHealth", 
    "maxMutableDamage", 
    "maxPiercingPower", 
    "maxSteeringLockAngle", 
    "mechanicsReloadDelay", 
    "minMutableDamage", 
    "minPiercingPower", 
    "piercingPower", 
    "pitchLimits", 
    "radioDistance", 
    "relativeArmor", 
    "relativeCamouflage", 
    "relativeMobility", 
    "relativePower", 
    "relativeVisibility", 
    "reloadTime", 
    "reloadTimeSecs", 
    "reloadTimeSecsSituational", 
    "reloadTimeSituational", 
    "rocketAccelerationEnginePower", 
    "rocketAccelerationReuseAndDuration", 
    "rocketAccelerationSpeedLimits", 
    "shellLoadingTime", 
    "shellLoadingTimeSituational", 
    "shotDispersionAngle", 
    "shotDispersionAngleSituational", 
    "softGroundFactor", 
    "speedLimits", 
    "stunMaxDuration", 
    "stunMinDuration", 
    "switchOffTime", 
    "switchOnTime", 
    "switchTime", 
    "temperatureAvgDamagePerMinute", 
    "temperatureReloadTime", 
    "turboshaftBurstFireRate", 
    "turboshaftEnginePower", 
    "turboshaftInvisibilityMovingFactor", 
    "turboshaftInvisibilityStillFactor", 
    "turboshaftSpeedModeSpeed", 
    "turboshaftSwitchOffTime", 
    "turboshaftSwitchOnTime", 
    "turboshaftSwitchTime", 
    "turretArmor", 
    "turretRotationSpeed", 
    "turretYawLimits", 
    "twinGunSwitchFireModeTime", 
    "twinGunTopSpeed", 
    "vehicleEnemySpottingTime", 
    "vehicleGunShotDispersionTurretRotation", 
    "vehicleWeight", 
    "wheelRiseSpeed", 
    "wheeledSpeedModeSpeed", 
    "wheeledSwitchOffTime", 
    "wheeledSwitchOnTime", 
    "wheeledSwitchTime", 
    "wheelsRotationSpeed"
  ], 
  "bases": [
    "gui.shared.items_parameters.base_params.ParameterBase"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams._VehicleParams__adjustmentCoefficient

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, paramName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams._VehicleParams__calcClipFireRate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams._VehicleParams__calcClipFireRateSituational

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams._VehicleParams__calcParamWithSkillFactorAmp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams._VehicleParams__calcRealChassisRepairTime

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles, Vehicle Physics and Movement

### gui.shared.items_parameters.params.VehicleParams._VehicleParams__calcReloadTime

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams._VehicleParams__calculateCircularVisionRadius

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams._VehicleParams__calculateDamageOrPiercingRandom

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** Damage and Destruction, User Interface, Penetration and Ricochets, Vehicles

### gui.shared.items_parameters.params.VehicleParams._VehicleParams__currentShot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams._VehicleParams__getChassisPhysics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** Vehicle Physics and Movement, User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams._VehicleParams__getEnginePhysics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles, Vehicle Physics and Movement

### gui.shared.items_parameters.params.VehicleParams._VehicleParams__getEnginePower

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, power)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles, Vehicle Physics and Movement

### gui.shared.items_parameters.params.VehicleParams._VehicleParams__getFactorValueFromSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillName, argName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** Crew and Skills, User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams._VehicleParams__getGunYawLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams._VehicleParams__getInvisibilityValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemDescription)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** Detection and Visibility, User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams._VehicleParams__getKpiValueFromSkillConfig

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** Crew and Skills, User Interface, Resources and Configuration, Vehicles

### gui.shared.items_parameters.params.VehicleParams._VehicleParams__getPitchLimitsValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams._VehicleParams__getRealSpeedLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles, Vehicle Physics and Movement

### gui.shared.items_parameters.params.VehicleParams._VehicleParams__getSwitchOffTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams._VehicleParams__getSwitchOnTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams._VehicleParams__getTerrainResistanceFactors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Maps and Environment, Vehicles

### gui.shared.items_parameters.params.VehicleParams._VehicleParams__hasAutoReload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams._VehicleParams__hasBurst

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams._VehicleParams__hasClipGun

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams._VehicleParams__hasDualGun

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams._VehicleParams__hasHydraulicSiegeMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams._VehicleParams__hasTurboshaftSwitchMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams._VehicleParams__hasTurret

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Turrets and Guns, Vehicles

### gui.shared.items_parameters.params.VehicleParams._VehicleParams__hasTwinGun

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams._VehicleParams__hasUnlimitedClipGun

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams._VehicleParams__hasUnsupportedSwitchMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams._VehicleParams__hasVehicleMechanic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleMechanic)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams._VehicleParams__hasWheeledSwitchMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams._VehicleParams__mapGrounds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams._VehicleParams__shotDispersionAngle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** Aiming and Accuracy, User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams._VehicleParams__speedLimits

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles, Vehicle Physics and Movement

### gui.shared.items_parameters.params.VehicleParams._getVehicleDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** Vehicles, User Interface, Python API and Object Model, XML and Game Configuration

### gui.shared.items_parameters.params.VehicleParams.aimingTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** Aiming and Accuracy, User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams.aimingTimeSituational

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** Aiming and Accuracy, User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams.artNotificationDelayFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Social Features and Communication, Timers and Scheduling, Vehicles

### gui.shared.items_parameters.params.VehicleParams.artNotificationDelayFactorSituational

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Social Features and Communication, Timers and Scheduling, Vehicles

### gui.shared.items_parameters.params.VehicleParams.autoReloadTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams.autoReloadTimeSituational

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams.autoShootClipFireRate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams.autoShootClipFireRateSituational

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams.avgDamage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** Damage and Destruction, User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams.avgDamagePerMinute

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** Damage and Destruction, User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams.avgDamagePerMinuteSituational

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** Damage and Destruction, User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams.avgDamagePerSecond

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** Damage and Destruction, User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams.avgPiercingPower

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Penetration and Ricochets, Vehicles

### gui.shared.items_parameters.params.VehicleParams.burstFireRate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams.chargeTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams.chassisRepairTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles, Vehicle Physics and Movement

### gui.shared.items_parameters.params.VehicleParams.chassisRepairTimeSituational

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles, Vehicle Physics and Movement

### gui.shared.items_parameters.params.VehicleParams.chassisRotationSpeed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** Vehicle Physics and Movement, User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams.circularVisionRadius

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams.circularVisionRadiusSituational

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams.clipFireRate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams.clipFireRateSituational

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams.continuousShotsPerMinute

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams.damage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** Damage and Destruction, User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams.damagedModulesDetectionTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** Damage and Destruction, Detection and Visibility, User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams.damagedModulesDetectionTimeSituational

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** Damage and Destruction, Detection and Visibility, User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams.dualAccuracyAfterShotDispersionAngle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** Aiming and Accuracy, User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams.dualAccuracyCoolingDelay

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** Aiming and Accuracy, User Interface, Timers and Scheduling, Vehicles

### gui.shared.items_parameters.params.VehicleParams.enginePower

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles, Vehicle Physics and Movement

### gui.shared.items_parameters.params.VehicleParams.enginePowerPerTon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles, Vehicle Physics and Movement

### gui.shared.items_parameters.params.VehicleParams.explosionRadius

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** Visual Effects, User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams.fireExtinguishingRate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams.getAllDataDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams.getBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams.getParamsDict

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams.getPenalties

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams.gunYawLimits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams.hullArmor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** Armor and Protection, User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams.invisibilityFactorAtShot

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** Detection and Visibility, User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams.invisibilityMovingFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** Detection and Visibility, User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams.invisibilityStillFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** Detection and Visibility, User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams.maxHealth

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** Damage and Destruction, User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams.maxMutableDamage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** Damage and Destruction, User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams.maxPiercingPower

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Penetration and Ricochets, Vehicles

### gui.shared.items_parameters.params.VehicleParams.maxSteeringLockAngle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams.mechanicsReloadDelay

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Timers and Scheduling, Vehicles

### gui.shared.items_parameters.params.VehicleParams.minMutableDamage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** Damage and Destruction, User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams.minPiercingPower

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Penetration and Ricochets, Vehicles

### gui.shared.items_parameters.params.VehicleParams.piercingPower

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Penetration and Ricochets, Vehicles

### gui.shared.items_parameters.params.VehicleParams.pitchLimits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams.radioDistance

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams.relativeArmor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** Armor and Protection, User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams.relativeCamouflage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** Vehicle Customization, Detection and Visibility, User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams.relativeMobility

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams.relativePower

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams.relativeVisibility

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** Detection and Visibility, User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams.reloadTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams.reloadTimeSecs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams.reloadTimeSecsSituational

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams.reloadTimeSituational

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams.rocketAccelerationEnginePower

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** Vehicle Physics and Movement, User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams.rocketAccelerationReuseAndDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles, Vehicle Physics and Movement

### gui.shared.items_parameters.params.VehicleParams.rocketAccelerationSpeedLimits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** Vehicle Physics and Movement, User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams.shellLoadingTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams.shellLoadingTimeSituational

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** Ballistics and Shells, User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams.shotDispersionAngle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** Aiming and Accuracy, User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams.shotDispersionAngleSituational

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** Aiming and Accuracy, User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams.softGroundFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams.speedLimits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles, Vehicle Physics and Movement

### gui.shared.items_parameters.params.VehicleParams.stunMaxDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams.stunMinDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams.switchOffTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams.switchOnTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams.switchTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams.temperatureAvgDamagePerMinute

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** Damage and Destruction, User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams.temperatureReloadTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams.turboshaftBurstFireRate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams.turboshaftEnginePower

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles, Vehicle Physics and Movement

### gui.shared.items_parameters.params.VehicleParams.turboshaftInvisibilityMovingFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** Detection and Visibility, User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams.turboshaftInvisibilityStillFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** Detection and Visibility, User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams.turboshaftSpeedModeSpeed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles, Vehicle Physics and Movement

### gui.shared.items_parameters.params.VehicleParams.turboshaftSwitchOffTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams.turboshaftSwitchOnTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams.turboshaftSwitchTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams.turretArmor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** Armor and Protection, User Interface, Turrets and Guns, Vehicles

### gui.shared.items_parameters.params.VehicleParams.turretRotationSpeed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Turrets and Guns, Vehicles, Vehicle Physics and Movement

### gui.shared.items_parameters.params.VehicleParams.turretYawLimits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Turrets and Guns, Vehicles

### gui.shared.items_parameters.params.VehicleParams.twinGunSwitchFireModeTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams.twinGunTopSpeed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles, Vehicle Physics and Movement

### gui.shared.items_parameters.params.VehicleParams.vehicleEnemySpottingTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** Detection and Visibility, User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams.vehicleGunShotDispersionTurretRotation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** Aiming and Accuracy, User Interface, Turrets and Guns, Vehicles

### gui.shared.items_parameters.params.VehicleParams.vehicleWeight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams.wheelRiseSpeed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles, Vehicle Physics and Movement

### gui.shared.items_parameters.params.VehicleParams.wheeledSpeedModeSpeed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles, Vehicle Physics and Movement

### gui.shared.items_parameters.params.VehicleParams.wheeledSwitchOffTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams.wheeledSwitchOnTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams.wheeledSwitchTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params.VehicleParams.wheelsRotationSpeed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.VehicleParams"
}

**Additional Topics:** User Interface, Vehicles, Vehicle Physics and Movement

### gui.shared.items_parameters.params.WHEELED_SPEED_MODE_SPEED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

wheeledSpeedModeSpeed

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicle Physics and Movement

### gui.shared.items_parameters.params.WHEELED_SWITCH_OFF_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

wheeledSwitchOffTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.WHEELED_SWITCH_ON_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

wheeledSwitchOnTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.WHEELED_SWITCH_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

wheeledSwitchTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.WeightedParam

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

### gui.shared.items_parameters.params.WeightedParam.weight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params.WeightedParam"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params._DO_TTC_LOG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params._Invisibility

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_Invisibility(current, atShot)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "atShot", 
    "current"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Detection and Visibility, User Interface

### gui.shared.items_parameters.params._Invisibility._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params._Invisibility"
}

**Additional Topics:** Detection and Visibility, User Interface

### gui.shared.items_parameters.params._Invisibility._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _Invisibility object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params._Invisibility"
}

**Additional Topics:** Detection and Visibility, User Interface

### gui.shared.items_parameters.params._Invisibility._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _Invisibility object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params._Invisibility"
}

**Additional Topics:** Detection and Visibility, User Interface

### gui.shared.items_parameters.params._Invisibility.atShot

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params._Invisibility"
}

**Additional Topics:** Detection and Visibility, User Interface

### gui.shared.items_parameters.params._Invisibility.current

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params._Invisibility"
}

**Additional Topics:** Detection and Visibility, User Interface

### gui.shared.items_parameters.params._PenaltyInfo

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_PenaltyInfo(roleName, value, vehicleIsNotNative)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "roleName", 
    "value", 
    "vehicleIsNotNative"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params._PenaltyInfo._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params._PenaltyInfo"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params._PenaltyInfo._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _PenaltyInfo object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params._PenaltyInfo"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params._PenaltyInfo._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _PenaltyInfo object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params._PenaltyInfo"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params._PenaltyInfo.roleName

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params._PenaltyInfo"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params._PenaltyInfo.value

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params._PenaltyInfo"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params._PenaltyInfo.vehicleIsNotNative

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params._PenaltyInfo"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params._Weight

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_Weight(current, max)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "current", 
    "max"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params._Weight._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params._Weight"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params._Weight._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _Weight object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params._Weight"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params._Weight._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _Weight object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params._Weight"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params._Weight.current

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params._Weight"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params._Weight.max

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params._Weight"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params._processExtraBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.shared.items_parameters.params._timesToSecs

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (timesPerMinutes)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params._universalSum

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (a, b)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.ceil

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

ceil(x)

Return the ceiling of x as a float.
This is the smallest integral value >= x.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.computeDamageAtDist

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Damage and Destruction, User Interface

### gui.shared.items_parameters.params.computePiercingPowerAtDist

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Penetration and Ricochets

### gui.shared.items_parameters.params.crewMemberRealSkillLevel

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, User Interface

### gui.shared.items_parameters.params.decimal_round

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.floor

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

floor(x)

Return the floor of x as a float.
This is the largest integral value <= x.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.getClientCoolingDelay

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescr, factors)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface, Timers and Scheduling

### gui.shared.items_parameters.params.getClientShotDispersion

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescr, shotDispersionFactor)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Aiming and Accuracy, Client-Server Communication, User Interface

### gui.shared.items_parameters.params.getHeatedAimingTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (aimingTime, descr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Aiming and Accuracy, User Interface

### gui.shared.items_parameters.params.getMaxSteeringLockAngle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (axleSteeringLockAngles)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.getMechanicsReloadDelay

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (mechanicsParams)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Timers and Scheduling

### gui.shared.items_parameters.params.getOptionalDeviceWeight

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemDescr, vehicleDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.shared.items_parameters.params.getRocketAccelerationEnginePower

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescr, value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Physics and Movement, User Interface

### gui.shared.items_parameters.params.getRocketAccelerationKpiFactors

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicle Physics and Movement

### gui.shared.items_parameters.params.getShotsPerMinute

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.getTemperatureRateOfFire

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.getTurboshaftEnginePower

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescr, _)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicle Physics and Movement

### gui.shared.items_parameters.params.getTypeInfoByIndex

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (typeIndex)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.hasVehicleDescrMechanic

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescriptor, mechanicKey)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.items_parameters.params.isAutoReloadGun

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (gun)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.isDualGun

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (gun)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.isOverheatedUnlimitedGun

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (descr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.isSkillLearnt

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (skillName, vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, User Interface

### gui.shared.items_parameters.params.isStunParamVisible

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (shellDict)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.isTemperatureGun

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (descr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.isTwinGun

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (gun)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.isUnlimitedClipGun

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (gun)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.iteritems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.itervalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.lmap

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

map(function, sequence[, sequence, ...]) -> list

Return a list of the results of applying the function to the items of
the argument sequence(s).  If more than one sequence is given, the
function is called with an argument list consisting of the corresponding
item of each sequence, substituting None for missing values when not all
sequences have the same length.  If the function is None, return a list of
the items of the sequence (or a list of tuples if more than one sequence).

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface, Maps and Environment

### gui.shared.items_parameters.params.lzip

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

zip(seq1 [, seq2 [...]]) -> [(seq1[0], seq2[0] ...), (...)]

Return a list of tuples, where each tuple contains the i-th element
from each of the argument sequences.  The returned list is truncated
in length to the length of the shortest argument sequence.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.map

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

imap(func, *iterables) --> imap object

Make an iterator that computes the function using arguments from
each of the iterables.  Like map() except that it returns
an iterator instead of a list and that it stops when the shortest
iterable is exhausted instead of filling in None for shorter
iterables.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Maps and Environment

### gui.shared.items_parameters.params.map.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params.map"
}

**Additional Topics:** User Interface, Maps and Environment

### gui.shared.items_parameters.params.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.old_div

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (a, b)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.rateParameterState

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.round_py2_style

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, User Interface

### gui.shared.items_parameters.params.round_py2_style_int

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, User Interface

### gui.shared.items_parameters.params.zip

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

izip(iter1 [,iter2 [...]]) --> izip object

Return a izip object whose .next() method returns a tuple where
the i-th element comes from the i-th iterable argument.  The .next()
method continues until the shortest iterable in the argument sequence
is exhausted and then it raises StopIteration.  Works like the zip()
function but consumes less memory by returning an iterator instead of
a list.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.zip.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params.zip"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.zip_longest

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

izip_longest(iter1 [,iter2 [...]], [fillvalue=None]) --> izip_longest object

Return an izip_longest object whose .next() method returns a tuple where
the i-th element comes from the i-th iterable argument.  The .next()
method continues until the longest iterable in the argument sequence
is exhausted and then it raises StopIteration.  When the shorter iterables
are exhausted, the fillvalue is substituted in their place.  The fillvalue
defaults to None or can be specified by a keyword argument.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params.zip_longest.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params.zip_longest"
}

**Additional Topics:** User Interface

## Relationships

- gui.shared.items_parameters.params.SHELL_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.params - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.shared.items_parameters.params - **IMPORTS** -> items.utils (Runtime module namespace reference)
- gui.shared.items_parameters.params.KPI - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.params.KPI - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.KPI.name (Runtime property descriptor)
- gui.shared.items_parameters.params.KPI - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.KPI.vehicleTypes (Runtime property descriptor)
- gui.shared.items_parameters.params.KPI - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.KPI.type (Runtime property descriptor)
- gui.shared.items_parameters.params.KPI - **DECLARES_METHOD** -> gui.shared.items_parameters.params.KPI.getLongDescriptionR (Runtime class dictionary)
- gui.shared.items_parameters.params.KPI - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.KPI.value (Runtime property descriptor)
- gui.shared.items_parameters.params.KPI - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.KPI.specValue (Runtime property descriptor)
- gui.shared.items_parameters.params.KPI - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.KPI.isDebuff (Runtime property descriptor)
- gui.shared.items_parameters.params.KPI - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.KPI.isPositive (Runtime property descriptor)
- gui.shared.items_parameters.params.KPI - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.KPI.situational (Runtime property descriptor)
- gui.shared.items_parameters.params.KPI - **DECLARES_METHOD** -> gui.shared.items_parameters.params.KPI.getDescriptionR (Runtime class dictionary)
- gui.shared.items_parameters.params.KPI - **DECLARES_METHOD** -> gui.shared.items_parameters.params.KPI.Type (Runtime class dictionary)
- gui.shared.items_parameters.params.KPI - **DECLARES_METHOD** -> gui.shared.items_parameters.params.KPI.Name (Runtime class dictionary)
- gui.shared.items_parameters.params - **IMPORTS** -> operator (Runtime module namespace reference)
- gui.shared.items_parameters.params._Invisibility - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.shared.items_parameters.params._Invisibility - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params._Invisibility.atShot (Runtime property descriptor)
- gui.shared.items_parameters.params._Invisibility - **DECLARES_METHOD** -> gui.shared.items_parameters.params._Invisibility._make (Runtime class dictionary)
- gui.shared.items_parameters.params._Invisibility - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params._Invisibility.current (Runtime property descriptor)
- gui.shared.items_parameters.params._Invisibility - **DECLARES_METHOD** -> gui.shared.items_parameters.params._Invisibility._replace (Runtime class dictionary)
- gui.shared.items_parameters.params._Invisibility - **DECLARES_METHOD** -> gui.shared.items_parameters.params._Invisibility._asdict (Runtime class dictionary)
- gui.shared.items_parameters.params - **IMPORTS** -> copy (Runtime module namespace reference)
- gui.shared.items_parameters.params.BonusTypes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.params - **IMPORTS** -> items.tankmen (Runtime module namespace reference)
- gui.shared.items_parameters.params - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.shared.items_parameters.params.ParameterBase - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.params.ParameterBase - **DECLARES_METHOD** -> gui.shared.items_parameters.params.ParameterBase._extractRawParams (Runtime class dictionary)
- gui.shared.items_parameters.params.ParameterBase - **DECLARES_METHOD** -> gui.shared.items_parameters.params.ParameterBase._getCompatible (Runtime class dictionary)
- gui.shared.items_parameters.params.ParameterBase - **DECLARES_METHOD** -> gui.shared.items_parameters.params.ParameterBase.getParamsDict (Runtime class dictionary)
- gui.shared.items_parameters.params.ParameterBase - **DECLARES_METHOD** -> gui.shared.items_parameters.params.ParameterBase.getAllDataDict (Runtime class dictionary)
- gui.shared.items_parameters.params.ParameterBase - **DECLARES_METHOD** -> gui.shared.items_parameters.params.ParameterBase._getRawParams (Runtime class dictionary)
- gui.shared.items_parameters.params.ParameterBase - **DECLARES_METHOD** -> gui.shared.items_parameters.params.ParameterBase._getPrecachedInfo (Runtime class dictionary)
- gui.shared.items_parameters.params - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.shared.items_parameters.params.WeightedParam - **INHERITS** -> gui.shared.items_parameters.base_params.CompatibleParams (Runtime class __bases__)
- gui.shared.items_parameters.params.WeightedParam - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.WeightedParam.weight (Runtime property descriptor)
- gui.shared.items_parameters.params - **IMPORTS** -> items.components.component_constants (Runtime module namespace reference)
- gui.shared.items_parameters.params.PARAM_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.params.zip_longest - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.params.zip_longest - **DECLARES_METHOD** -> gui.shared.items_parameters.params.zip_longest.next (Runtime class dictionary)
- gui.shared.items_parameters.params.zip - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.params.zip - **DECLARES_METHOD** -> gui.shared.items_parameters.params.zip.next (Runtime class dictionary)
- gui.shared.items_parameters.params._PenaltyInfo - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.shared.items_parameters.params._PenaltyInfo - **DECLARES_METHOD** -> gui.shared.items_parameters.params._PenaltyInfo._make (Runtime class dictionary)
- gui.shared.items_parameters.params._PenaltyInfo - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params._PenaltyInfo.value (Runtime property descriptor)
- gui.shared.items_parameters.params._PenaltyInfo - **DECLARES_METHOD** -> gui.shared.items_parameters.params._PenaltyInfo._replace (Runtime class dictionary)
- gui.shared.items_parameters.params._PenaltyInfo - **DECLARES_METHOD** -> gui.shared.items_parameters.params._PenaltyInfo._asdict (Runtime class dictionary)
- gui.shared.items_parameters.params._PenaltyInfo - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params._PenaltyInfo.roleName (Runtime property descriptor)
- gui.shared.items_parameters.params._PenaltyInfo - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params._PenaltyInfo.vehicleIsNotNative (Runtime property descriptor)
- gui.shared.items_parameters.params.ParamsDictProxy - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.params.ParamsDictProxy - **DECLARES_METHOD** -> gui.shared.items_parameters.params.ParamsDictProxy.keys (Runtime class dictionary)
- gui.shared.items_parameters.params.ParamsDictProxy - **DECLARES_METHOD** -> gui.shared.items_parameters.params.ParamsDictProxy.items (Runtime class dictionary)
- gui.shared.items_parameters.params.ParamsDictProxy - **DECLARES_METHOD** -> gui.shared.items_parameters.params.ParamsDictProxy.get (Runtime class dictionary)
- gui.shared.items_parameters.params.ParamsDictProxy - **DECLARES_METHOD** -> gui.shared.items_parameters.params.ParamsDictProxy._ParamsDictProxy__checkConditions (Runtime class dictionary)
- gui.shared.items_parameters.params.ParamsDictProxy - **DECLARES_METHOD** -> gui.shared.items_parameters.params.ParamsDictProxy.pop (Runtime class dictionary)
- gui.shared.items_parameters.params.ParamsDictProxy - **DECLARES_METHOD** -> gui.shared.items_parameters.params.ParamsDictProxy.values (Runtime class dictionary)
- gui.shared.items_parameters.params.ParamsDictProxy - **DECLARES_METHOD** -> gui.shared.items_parameters.params.ParamsDictProxy.iteritems (Runtime class dictionary)
- gui.shared.items_parameters.params.ParamsDictProxy - **DECLARES_METHOD** -> gui.shared.items_parameters.params.ParamsDictProxy._ParamsDictProxy__loadAllValues (Runtime class dictionary)
- gui.shared.items_parameters.params.OptionalDeviceParams - **INHERITS** -> gui.shared.items_parameters.base_params.WeightedParam (Runtime class __bases__)
- gui.shared.items_parameters.params.OptionalDeviceParams - **DECLARES_METHOD** -> gui.shared.items_parameters.params.OptionalDeviceParams._getCompatible (Runtime class dictionary)
- gui.shared.items_parameters.params.OptionalDeviceParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.OptionalDeviceParams.weight (Runtime property descriptor)
- gui.shared.items_parameters.params.OptionalDeviceParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.OptionalDeviceParams.nations (Runtime property descriptor)
- gui.shared.items_parameters.params._Weight - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.shared.items_parameters.params._Weight - **DECLARES_METHOD** -> gui.shared.items_parameters.params._Weight._make (Runtime class dictionary)
- gui.shared.items_parameters.params._Weight - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params._Weight.max (Runtime property descriptor)
- gui.shared.items_parameters.params._Weight - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params._Weight.current (Runtime property descriptor)
- gui.shared.items_parameters.params._Weight - **DECLARES_METHOD** -> gui.shared.items_parameters.params._Weight._replace (Runtime class dictionary)
- gui.shared.items_parameters.params._Weight - **DECLARES_METHOD** -> gui.shared.items_parameters.params._Weight._asdict (Runtime class dictionary)
- gui.shared.items_parameters.params - **IMPORTS** -> gui.shared.items_parameters.functions (Runtime module namespace reference)
- gui.shared.items_parameters.params.EquipmentParams - **INHERITS** -> gui.shared.items_parameters.base_params.ParameterBase (Runtime class __bases__)
- gui.shared.items_parameters.params.EquipmentParams - **DECLARES_METHOD** -> gui.shared.items_parameters.params.EquipmentParams.getParamsDict (Runtime class dictionary)
- gui.shared.items_parameters.params.EquipmentParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.EquipmentParams.equipmentType (Runtime property descriptor)
- gui.shared.items_parameters.params.EquipmentParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.EquipmentParams.nations (Runtime property descriptor)
- gui.shared.items_parameters.params - **IMPORTS** -> math (Runtime module namespace reference)
- gui.shared.items_parameters.params.VehicleParams - **INHERITS** -> gui.shared.items_parameters.base_params.ParameterBase (Runtime class __bases__)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.turretArmor (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.minMutableDamage (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.params.VehicleParams._VehicleParams__hasWheeledSwitchMode (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.hullArmor (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.stunMaxDuration (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.wheeledSwitchOnTime (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.autoShootClipFireRate (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.wheeledSpeedModeSpeed (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.turboshaftSpeedModeSpeed (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.params.VehicleParams._VehicleParams__getRealSpeedLimit (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.vehicleEnemySpottingTime (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.enginePowerPerTon (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.autoReloadTimeSituational (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.params.VehicleParams._VehicleParams__currentShot (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.shellLoadingTimeSituational (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.params.VehicleParams.getPenalties (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.rocketAccelerationReuseAndDuration (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.params.VehicleParams._VehicleParams__hasAutoReload (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.params.VehicleParams._VehicleParams__getInvisibilityValues (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.dualAccuracyCoolingDelay (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.artNotificationDelayFactorSituational (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.twinGunTopSpeed (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.params.VehicleParams._VehicleParams__hasClipGun (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.turboshaftEnginePower (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.minPiercingPower (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.wheelRiseSpeed (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.autoReloadTime (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.clipFireRate (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.speedLimits (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.params.VehicleParams.getBonuses (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.pitchLimits (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.params.VehicleParams._VehicleParams__calcReloadTime (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.shellLoadingTime (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.twinGunSwitchFireModeTime (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.turboshaftSwitchTime (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.params.VehicleParams._VehicleParams__getTerrainResistanceFactors (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.params.VehicleParams._VehicleParams__getKpiValueFromSkillConfig (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.relativeArmor (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.wheeledSwitchOffTime (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.clipFireRateSituational (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.params.VehicleParams.getAllDataDict (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.invisibilityMovingFactor (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.reloadTimeSecsSituational (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.mechanicsReloadDelay (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.params.VehicleParams._VehicleParams__mapGrounds (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.shotDispersionAngle (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.params.VehicleParams._VehicleParams__calcRealChassisRepairTime (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.params.VehicleParams._VehicleParams__getChassisPhysics (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.params.VehicleParams._VehicleParams__hasHydraulicSiegeMode (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.params.VehicleParams._VehicleParams__hasDualGun (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.params.VehicleParams._VehicleParams__hasBurst (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.continuousShotsPerMinute (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.maxMutableDamage (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.switchOffTime (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.params.VehicleParams._VehicleParams__hasVehicleMechanic (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.params.VehicleParams._VehicleParams__speedLimits (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.chassisRotationSpeed (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.params.VehicleParams._VehicleParams__adjustmentCoefficient (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.turretRotationSpeed (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.explosionRadius (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.params.VehicleParams._VehicleParams__hasUnsupportedSwitchMode (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.params.VehicleParams._VehicleParams__getEnginePhysics (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.damagedModulesDetectionTime (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.switchOnTime (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.vehicleGunShotDispersionTurretRotation (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.aimingTimeSituational (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.params.VehicleParams._VehicleParams__getSwitchOnTime (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.wheelsRotationSpeed (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.invisibilityStillFactor (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.artNotificationDelayFactor (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.vehicleWeight (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.params.VehicleParams._VehicleParams__getEnginePower (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.params.VehicleParams._VehicleParams__calculateCircularVisionRadius (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.maxHealth (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.avgDamagePerSecond (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.fireExtinguishingRate (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.reloadTimeSecs (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.params.VehicleParams._getVehicleDescriptor (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.dualAccuracyAfterShotDispersionAngle (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.avgDamage (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.turretYawLimits (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.params.VehicleParams._VehicleParams__hasTurboshaftSwitchMode (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.params.VehicleParams.getParamsDict (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.avgDamagePerMinuteSituational (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.params.VehicleParams._VehicleParams__hasUnlimitedClipGun (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.burstFireRate (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.relativeMobility (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.params.VehicleParams._VehicleParams__calcParamWithSkillFactorAmp (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.turboshaftSwitchOnTime (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.params.VehicleParams._VehicleParams__getGunYawLimits (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.maxPiercingPower (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.avgPiercingPower (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.circularVisionRadius (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.switchTime (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.avgDamagePerMinute (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.gunYawLimits (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.aimingTime (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.radioDistance (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.turboshaftInvisibilityMovingFactor (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.rocketAccelerationSpeedLimits (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.params.VehicleParams._VehicleParams__calcClipFireRate (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.shotDispersionAngleSituational (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.turboshaftBurstFireRate (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.temperatureReloadTime (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.chassisRepairTime (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.damagedModulesDetectionTimeSituational (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.reloadTime (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.circularVisionRadiusSituational (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.damage (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.params.VehicleParams._VehicleParams__getSwitchOffTime (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.chassisRepairTimeSituational (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.reloadTimeSituational (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.maxSteeringLockAngle (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.params.VehicleParams._VehicleParams__hasTurret (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.params.VehicleParams._VehicleParams__hasTwinGun (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.wheeledSwitchTime (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.params.VehicleParams._VehicleParams__calcClipFireRateSituational (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.piercingPower (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.relativeVisibility (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.chargeTime (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.params.VehicleParams._VehicleParams__shotDispersionAngle (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.softGroundFactor (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.autoShootClipFireRateSituational (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.relativePower (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.params.VehicleParams._VehicleParams__getFactorValueFromSkill (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.params.VehicleParams._VehicleParams__calculateDamageOrPiercingRandom (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.params.VehicleParams._VehicleParams__getPitchLimitsValues (Runtime class dictionary)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.relativeCamouflage (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.temperatureAvgDamagePerMinute (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.stunMinDuration (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.turboshaftSwitchOffTime (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.invisibilityFactorAtShot (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.rocketAccelerationEnginePower (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.turboshaftInvisibilityStillFactor (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params.VehicleParams.enginePower (Runtime property descriptor)
- gui.shared.items_parameters.params.VehicleMechanicKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.params - **EXPOSES_RUNTIME_INSTANCE** -> items.ITEM_TYPES (Instance found in module global namespace)
- gui.shared.items_parameters.params.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.shared.items_parameters.params.Sequence - **INHERITS** -> _abcoll.Sized (Runtime class __bases__)
- gui.shared.items_parameters.params.Sequence - **INHERITS** -> _abcoll.Iterable (Runtime class __bases__)
- gui.shared.items_parameters.params.Sequence - **INHERITS** -> _abcoll.Container (Runtime class __bases__)
- gui.shared.items_parameters.params.Sequence - **DECLARES_METHOD** -> gui.shared.items_parameters.params.Sequence.count (Runtime class dictionary)
- gui.shared.items_parameters.params.Sequence - **DECLARES_METHOD** -> gui.shared.items_parameters.params.Sequence.index (Runtime class dictionary)
- gui.shared.items_parameters.params.map - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.params.map - **DECLARES_METHOD** -> gui.shared.items_parameters.params.map.next (Runtime class dictionary)
- gui.shared.items_parameters.params.Iterable - **INHERITS** -> __builtin__.object (Runtime class __bases__)