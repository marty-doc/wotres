# gui.shared.items_parameters.comparator

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.items_parameters.comparator
- **Objects:** 63
- **Updated:** 2026-12-02 11:17:02

## Objects

### gui.shared.items_parameters.comparator

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/items_parameters/comparator.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 59, 
  "attribute_names": [
    "AUTO_SHOOT_CLIP_FIRE_RATE", 
    "BACKWARD_QUALITY_PARAMS", 
    "BURST_FIRE_RATE", 
    "BURST_TIME_INTERVAL", 
    "BonusTypes", 
    "CHASSIS_REPAIR_TIME", 
    "CONDITIONAL_BONUSES", 
    "CREW_LEVEL_INCREASE_AFFECTING_PARAMS", 
    "DEFAULT_AVG_VALUE", 
    "DISPERSION_RADIUS", 
    "DUAL_ACCURACY_COOLING_DELAY", 
    "DUAL_GUN_CHARGE_TIME", 
    "DUAL_GUN_RATE_TIME", 
    "ItemsComparator", 
    "KPI", 
    "NEGATIVE_PARAMS", 
    "NOT_HARD_DEPENDENCY", 
    "PARAMS_NORMALIZATION_MAP", 
    "PARAMS_WITH_IGNORED_EMPTY_VALUES", 
    "PARAM_STATE", 
    "PENETRATION_LOSS", 
    "ROUND_PARAMS", 
    "SHELL_LOADING_TIME_PROP_NAME", 
    "SHOT_DISPERSION_ANGLE", 
    "TURBOSHAFT_INVISIBILITY_MOVING_FACTOR", 
    "TURBOSHAFT_INVISIBILITY_STILL_FACTOR", 
    "TURBOSHAFT_SWITCH_TIME", 
    "TWIN_GUN_RELOAD_ONE_GUN_TIME", 
    "TWIN_GUN_RELOAD_TWO_GUN_TIME", 
    "VehiclesComparator", 
    "WHEELED_SWITCH_OFF_TIME", 
    "WHEELED_SWITCH_ON_TIME", 
    "_CUSTOM_QUALITY_PARAMS", 
    "_ParameterInfo", 
    "_getComparableValue", 
    "_getParamStateInfo", 
    "_logger", 
    "absolute_import", 
    "addParameterValuesOfTheSameType", 
    "collections", 
    "combineParameterInfos", 
    "decimal_round", 
    "first", 
    "getParamExtendedData", 
    "iteritems", 
    "logging", 
    "normalizeClipFireRateValue", 
    "normalizeShotDispersionValue", 
    "params_cache", 
    "rateParameterState", 
    "round_py2_style", 
    "sys", 
    "typing"
  ]
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.comparator.AUTO_SHOOT_CLIP_FIRE_RATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

autoShootClipFireRate

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.comparator.BURST_FIRE_RATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

burstFireRate

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.comparator.BURST_TIME_INTERVAL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

burstTimeInterval

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.comparator.BonusTypes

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

### gui.shared.items_parameters.comparator.CHASSIS_REPAIR_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

chassisRepairTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Vehicle Physics and Movement

### gui.shared.items_parameters.comparator.DISPERSION_RADIUS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

dispertionRadius

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Aiming and Accuracy, User Interface

### gui.shared.items_parameters.comparator.DUAL_ACCURACY_COOLING_DELAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

dualAccuracyCoolingDelay

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Aiming and Accuracy, User Interface, Timers and Scheduling

### gui.shared.items_parameters.comparator.DUAL_GUN_CHARGE_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

chargeTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.comparator.DUAL_GUN_RATE_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

rateTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.comparator.ItemsComparator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_getPenaltiesAndBonuses", 
    "getAllDifferentParams", 
    "getExtendedData", 
    "getPenalties"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.comparator.ItemsComparator._getPenaltiesAndBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.comparator.ItemsComparator"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.comparator.ItemsComparator.getAllDifferentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.comparator.ItemsComparator"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.comparator.ItemsComparator.getExtendedData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.comparator.ItemsComparator"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.items_parameters.comparator.ItemsComparator.getPenalties

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.comparator.ItemsComparator"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.comparator.KPI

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

### gui.shared.items_parameters.comparator.KPI.Name

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.comparator.KPI"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.comparator.KPI.Type

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.comparator.KPI"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.comparator.KPI.getDescriptionR

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.comparator.KPI"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.comparator.KPI.getLongDescriptionR

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.comparator.KPI"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.comparator.KPI.isDebuff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.comparator.KPI"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.comparator.KPI.isPositive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.comparator.KPI"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.comparator.KPI.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.comparator.KPI"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.comparator.KPI.situational

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.comparator.KPI"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.comparator.KPI.specValue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.comparator.KPI"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.comparator.KPI.type

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.comparator.KPI"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.comparator.KPI.value

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.comparator.KPI"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.comparator.KPI.vehicleTypes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.comparator.KPI"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.comparator.PARAM_STATE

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

### gui.shared.items_parameters.comparator.PENETRATION_LOSS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

penetrationLoss

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Penetration and Ricochets

### gui.shared.items_parameters.comparator.SHELL_LOADING_TIME_PROP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

shellLoadingTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Ballistics and Shells, User Interface

### gui.shared.items_parameters.comparator.SHOT_DISPERSION_ANGLE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

shotDispersionAngle

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Aiming and Accuracy, User Interface

### gui.shared.items_parameters.comparator.TURBOSHAFT_INVISIBILITY_MOVING_FACTOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

turboshaftInvisibilityMovingFactor

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Detection and Visibility, User Interface

### gui.shared.items_parameters.comparator.TURBOSHAFT_INVISIBILITY_STILL_FACTOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

turboshaftInvisibilityStillFactor

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Detection and Visibility, User Interface

### gui.shared.items_parameters.comparator.TURBOSHAFT_SWITCH_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

turboshaftSwitchTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.comparator.TWIN_GUN_RELOAD_ONE_GUN_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

reloadTimeSingleGun

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.comparator.TWIN_GUN_RELOAD_TWO_GUN_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

reloadTimeTwinGun

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.comparator.VehiclesComparator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_VehiclesComparator__getConditionalBonuses", 
    "_VehiclesComparator__getCurrentParamBonuses", 
    "_VehiclesComparator__getPossibleParamBonuses", 
    "_VehiclesComparator__getUnmatchedDependency", 
    "_getPenaltiesAndBonuses", 
    "getExtendedData", 
    "getPenalties", 
    "hasBonusOfType"
  ], 
  "bases": [
    "gui.shared.items_parameters.comparator.ItemsComparator"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.comparator.VehiclesComparator._VehiclesComparator__getConditionalBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, paramName, possibleBonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.comparator.VehiclesComparator"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.comparator.VehiclesComparator._VehiclesComparator__getCurrentParamBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, paramName, possibleBonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.comparator.VehiclesComparator"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.comparator.VehiclesComparator._VehiclesComparator__getPossibleParamBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, paramName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.comparator.VehiclesComparator"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.comparator.VehiclesComparator._VehiclesComparator__getUnmatchedDependency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, paramName, activeBonuses, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.comparator.VehiclesComparator"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.comparator.VehiclesComparator._getPenaltiesAndBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, paramName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.comparator.VehiclesComparator"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.comparator.VehiclesComparator.getExtendedData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.comparator.VehiclesComparator"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### gui.shared.items_parameters.comparator.VehiclesComparator.getPenalties

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, paramName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.comparator.VehiclesComparator"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.comparator.VehiclesComparator.hasBonusOfType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bnsType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.comparator.VehiclesComparator"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.comparator.WHEELED_SWITCH_OFF_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

wheeledSwitchOffTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.comparator.WHEELED_SWITCH_ON_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

wheeledSwitchOnTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.comparator._ParameterInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getParamDiff"
  ], 
  "bases": [
    "gui.shared.items_parameters.comparator._ParameterInfo"
  ]
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.comparator._ParameterInfo.getParamDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.comparator._ParameterInfo"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.comparator._getComparableValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (currentValue, comparableList, idx)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.comparator._getParamStateInfo

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.comparator._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.shared.items_parameters.comparator.addParameterValuesOfTheSameType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (val1, val2)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.comparator.combineParameterInfos

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (paramInfos)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.comparator.decimal_round

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.comparator.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.comparator.getParamExtendedData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.comparator.iteritems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.comparator.normalizeClipFireRateValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.comparator.normalizeShotDispersionValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Aiming and Accuracy, User Interface

### gui.shared.items_parameters.comparator.rateParameterState

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.comparator.round_py2_style

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, User Interface

## Relationships

- gui.shared.items_parameters.comparator._ParameterInfo - **INHERITS** -> gui.shared.items_parameters.comparator._ParameterInfo (Runtime class __bases__)
- gui.shared.items_parameters.comparator._ParameterInfo - **DECLARES_METHOD** -> gui.shared.items_parameters.comparator._ParameterInfo.getParamDiff (Runtime class dictionary)
- gui.shared.items_parameters.comparator.BonusTypes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.comparator.ItemsComparator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.comparator.ItemsComparator - **DECLARES_METHOD** -> gui.shared.items_parameters.comparator.ItemsComparator.getAllDifferentParams (Runtime class dictionary)
- gui.shared.items_parameters.comparator.ItemsComparator - **DECLARES_METHOD** -> gui.shared.items_parameters.comparator.ItemsComparator.getExtendedData (Runtime class dictionary)
- gui.shared.items_parameters.comparator.ItemsComparator - **DECLARES_METHOD** -> gui.shared.items_parameters.comparator.ItemsComparator.getPenalties (Runtime class dictionary)
- gui.shared.items_parameters.comparator.ItemsComparator - **DECLARES_METHOD** -> gui.shared.items_parameters.comparator.ItemsComparator._getPenaltiesAndBonuses (Runtime class dictionary)
- gui.shared.items_parameters.comparator - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.items_parameters.comparator - **IMPORTS** -> collections (Runtime module namespace reference)
- gui.shared.items_parameters.comparator - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.shared.items_parameters.comparator - **IMPORTS** -> sys (Runtime module namespace reference)
- gui.shared.items_parameters.comparator.PARAM_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.comparator - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.shared.items_parameters.comparator - **IMPORTS** -> gui.shared.items_parameters.params_cache (Runtime module namespace reference)
- gui.shared.items_parameters.comparator.KPI - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.comparator.KPI - **DECLARES_PROPERTY** -> gui.shared.items_parameters.comparator.KPI.name (Runtime property descriptor)
- gui.shared.items_parameters.comparator.KPI - **DECLARES_PROPERTY** -> gui.shared.items_parameters.comparator.KPI.vehicleTypes (Runtime property descriptor)
- gui.shared.items_parameters.comparator.KPI - **DECLARES_PROPERTY** -> gui.shared.items_parameters.comparator.KPI.type (Runtime property descriptor)
- gui.shared.items_parameters.comparator.KPI - **DECLARES_METHOD** -> gui.shared.items_parameters.comparator.KPI.getLongDescriptionR (Runtime class dictionary)
- gui.shared.items_parameters.comparator.KPI - **DECLARES_PROPERTY** -> gui.shared.items_parameters.comparator.KPI.value (Runtime property descriptor)
- gui.shared.items_parameters.comparator.KPI - **DECLARES_PROPERTY** -> gui.shared.items_parameters.comparator.KPI.specValue (Runtime property descriptor)
- gui.shared.items_parameters.comparator.KPI - **DECLARES_PROPERTY** -> gui.shared.items_parameters.comparator.KPI.isDebuff (Runtime property descriptor)
- gui.shared.items_parameters.comparator.KPI - **DECLARES_PROPERTY** -> gui.shared.items_parameters.comparator.KPI.isPositive (Runtime property descriptor)
- gui.shared.items_parameters.comparator.KPI - **DECLARES_PROPERTY** -> gui.shared.items_parameters.comparator.KPI.situational (Runtime property descriptor)
- gui.shared.items_parameters.comparator.KPI - **DECLARES_METHOD** -> gui.shared.items_parameters.comparator.KPI.getDescriptionR (Runtime class dictionary)
- gui.shared.items_parameters.comparator.KPI - **DECLARES_METHOD** -> gui.shared.items_parameters.comparator.KPI.Type (Runtime class dictionary)
- gui.shared.items_parameters.comparator.KPI - **DECLARES_METHOD** -> gui.shared.items_parameters.comparator.KPI.Name (Runtime class dictionary)
- gui.shared.items_parameters.comparator.VehiclesComparator - **INHERITS** -> gui.shared.items_parameters.comparator.ItemsComparator (Runtime class __bases__)
- gui.shared.items_parameters.comparator.VehiclesComparator - **DECLARES_METHOD** -> gui.shared.items_parameters.comparator.VehiclesComparator._VehiclesComparator__getConditionalBonuses (Runtime class dictionary)
- gui.shared.items_parameters.comparator.VehiclesComparator - **DECLARES_METHOD** -> gui.shared.items_parameters.comparator.VehiclesComparator._VehiclesComparator__getUnmatchedDependency (Runtime class dictionary)
- gui.shared.items_parameters.comparator.VehiclesComparator - **DECLARES_METHOD** -> gui.shared.items_parameters.comparator.VehiclesComparator.getExtendedData (Runtime class dictionary)
- gui.shared.items_parameters.comparator.VehiclesComparator - **DECLARES_METHOD** -> gui.shared.items_parameters.comparator.VehiclesComparator.getPenalties (Runtime class dictionary)
- gui.shared.items_parameters.comparator.VehiclesComparator - **DECLARES_METHOD** -> gui.shared.items_parameters.comparator.VehiclesComparator._getPenaltiesAndBonuses (Runtime class dictionary)
- gui.shared.items_parameters.comparator.VehiclesComparator - **DECLARES_METHOD** -> gui.shared.items_parameters.comparator.VehiclesComparator.hasBonusOfType (Runtime class dictionary)
- gui.shared.items_parameters.comparator.VehiclesComparator - **DECLARES_METHOD** -> gui.shared.items_parameters.comparator.VehiclesComparator._VehiclesComparator__getPossibleParamBonuses (Runtime class dictionary)
- gui.shared.items_parameters.comparator.VehiclesComparator - **DECLARES_METHOD** -> gui.shared.items_parameters.comparator.VehiclesComparator._VehiclesComparator__getCurrentParamBonuses (Runtime class dictionary)