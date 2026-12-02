# gui.shared.items_parameters

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.items_parameters
- **Objects:** 60
- **Updated:** 2026-12-02 11:17:00

## Objects

### gui.shared.items_parameters

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/items_parameters/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 88, 
  "attribute_names": [
    "AIMING_TIME_PROP_NAME", 
    "AUTO_RELOAD_PROP_NAME", 
    "BURST_FIRE_RATE", 
    "DAMAGE_INTERPOLATION_DIST_LAST", 
    "DAMAGE_PROP_NAME", 
    "DISPERSION_RADIUS_PROP_NAME", 
    "DUAL_ACCURACY_COOLING_DELAY", 
    "DUAL_GUN_CHARGE_TIME", 
    "DUAL_GUN_RATE_TIME", 
    "GUARANTEED_STUN_DURATION_PROP_NAME", 
    "MAX_MUTABLE_DAMAGE_PROP_NAME", 
    "MAX_RELATIVE_VALUE", 
    "MIN_MUTABLE_DAMAGE_PROP_NAME", 
    "NO_DATA", 
    "PIERCING_POWER_PROP_NAME", 
    "R", 
    "RELATIVE_PARAMS", 
    "RELOAD_MAGAZINE_TIME_PROP_NAME", 
    "RELOAD_TIME_PROP_NAME", 
    "RELOAD_TIME_SECS_PROP_NAME", 
    "SHELLS_COUNT_PROP_NAME", 
    "SHELLS_PROP_NAME", 
    "SHELL_LOADING_TIME_PROP_NAME", 
    "SHELL_RELOADING_TIME_PROP_NAME", 
    "STUN_DURATION_PROP_NAME", 
    "StationaryReloadParams", 
    "VEHICLE_TTC_ASPECTS", 
    "VehicleMechanicKeys", 
    "_DEFAULT_GUN_MECHANICS_FACTORS", 
    "_addAutoReload", 
    "_updateMinMaxValues", 
    "absolute_import", 
    "artefacts", 
    "backport", 
    "base_params", 
    "bonus_helper", 
    "calcGunParams", 
    "calcShellParams", 
    "ceil", 
    "comparator", 
    "component_constants", 
    "computeDamageAtDist", 
    "decimal_round", 
    "division", 
    "formatters", 
    "functions", 
    "getEquipmentParameters", 
    "getGunDescriptors", 
    "getMechanicsReloadDelay", 
    "getOptionalDeviceWeight", 
    "getShellDescriptors", 
    "getShellsLoadSize", 
    "getShotsPerMinute", 
    "hasVehicleDescrMechanic", 
    "isAutoReloadGun", 
    "isAutoShootGun", 
    "isBurstGun", 
    "isBustleFeedShotGun", 
    "isDualAccuracy", 
    "isDualGun", 
    "isLowChargeShotGun", 
    "isOverheatedUnlimitedGun", 
    "isShellCalibration", 
    "isTemperatureGun", 
    "isTwinGun", 
    "isUnlimitedClipGun", 
    "itervalues", 
    "module_params", 
    "old_div", 
    "param_name_helper", 
    "params", 
    "params_cache", 
    "params_constants", 
    "params_helper", 
    "shell_mechanics_helper", 
    "shell_params", 
    "sys", 
    "time_utils", 
    "vehicles", 
    "xml_reader"
  ]
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.AIMING_TIME_PROP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

aimingTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Aiming and Accuracy, User Interface

### gui.shared.items_parameters.AUTO_RELOAD_PROP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

autoReloadTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.BURST_FIRE_RATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

burstFireRate

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.DAMAGE_INTERPOLATION_DIST_LAST

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

500.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Damage and Destruction, User Interface

### gui.shared.items_parameters.DAMAGE_PROP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

damage

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Damage and Destruction, User Interface

### gui.shared.items_parameters.DISPERSION_RADIUS_PROP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

dispersionRadius

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Aiming and Accuracy, User Interface

### gui.shared.items_parameters.DUAL_ACCURACY_COOLING_DELAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

dualAccuracyCoolingDelay

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Aiming and Accuracy, User Interface, Timers and Scheduling

### gui.shared.items_parameters.DUAL_GUN_CHARGE_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

chargeTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.DUAL_GUN_RATE_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

rateTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.GUARANTEED_STUN_DURATION_PROP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

guaranteedStunDuration

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.MAX_MUTABLE_DAMAGE_PROP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

maxMutableDamage

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Damage and Destruction, User Interface

### gui.shared.items_parameters.MAX_RELATIVE_VALUE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1000

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.MIN_MUTABLE_DAMAGE_PROP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

minMutableDamage

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Damage and Destruction, User Interface

### gui.shared.items_parameters.NO_DATA

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

no data

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.PIERCING_POWER_PROP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

piercingPower

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Penetration and Ricochets

### gui.shared.items_parameters.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration

### gui.shared.items_parameters.RELOAD_MAGAZINE_TIME_PROP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

reloadMagazineTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.RELOAD_TIME_PROP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

reloadTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.RELOAD_TIME_SECS_PROP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

reloadTimeSecs

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.SHELLS_COUNT_PROP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

shellsCount

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Ballistics and Shells, User Interface

### gui.shared.items_parameters.SHELLS_PROP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

shells

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Ballistics and Shells, User Interface

### gui.shared.items_parameters.SHELL_LOADING_TIME_PROP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

shellLoadingTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Ballistics and Shells, User Interface

### gui.shared.items_parameters.SHELL_RELOADING_TIME_PROP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

shellReloadingTime

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Ballistics and Shells, User Interface

### gui.shared.items_parameters.STUN_DURATION_PROP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

stunDuration

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.StationaryReloadParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "MECHANICS_NAME", 
    "_applyMechanicsAttrs", 
    "_readMechanicsParams", 
    "finishingDelay", 
    "finishingSpeedFactor", 
    "fixAngles", 
    "getDefaultMechanicsMiscAttributes", 
    "preparingDelay", 
    "preparingSpeedFactor"
  ], 
  "bases": [
    "items.components.shared_components.GunMechanicsParams"
  ]
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.StationaryReloadParams._applyMechanicsAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attr, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.StationaryReloadParams"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.StationaryReloadParams._readMechanicsParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ctx, section, readModifiers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.StationaryReloadParams"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.StationaryReloadParams.getDefaultMechanicsMiscAttributes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.StationaryReloadParams"
}

**Additional Topics:** User Interface, XML and Game Configuration

### gui.shared.items_parameters.VEHICLE_TTC_ASPECTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "DEFAULT", 
    "RANGE", 
    "WHEN_MOVING", 
    "WHEN_SIEGE", 
    "WHEN_STILL"
  ], 
  "bases": []
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.VehicleMechanicKeys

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

### gui.shared.items_parameters._addAutoReload

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (result, configReloadTimes, shellsCount)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters._updateMinMaxValues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (targetDict, key, value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.calcGunParams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (gunDescr, descriptors)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.calcShellParams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (descriptors)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Ballistics and Shells, User Interface

### gui.shared.items_parameters.ceil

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

### gui.shared.items_parameters.computeDamageAtDist

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Damage and Destruction, User Interface

### gui.shared.items_parameters.decimal_round

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.getEquipmentParameters

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eqpDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.getGunDescriptors

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (gunDescr, vehicleDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Python API and Object Model, XML and Game Configuration

### gui.shared.items_parameters.getMechanicsReloadDelay

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (mechanicsParams)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Timers and Scheduling

### gui.shared.items_parameters.getOptionalDeviceWeight

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemDescr, vehicleDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.shared.items_parameters.getShellDescriptors

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (shellDescriptor, vehicleDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Ballistics and Shells, User Interface, Python API and Object Model, XML and Game Configuration

### gui.shared.items_parameters.getShellsLoadSize

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (gunDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Ballistics and Shells, User Interface

### gui.shared.items_parameters.getShotsPerMinute

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.hasVehicleDescrMechanic

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDescriptor, mechanicKey)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.items_parameters.isAutoReloadGun

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (gun)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.isAutoShootGun

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (gun)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.isBurstGun

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (gun)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.isBustleFeedShotGun

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (descr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.isDualAccuracy

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (gun)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Aiming and Accuracy, User Interface

### gui.shared.items_parameters.isDualGun

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (gun)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.isLowChargeShotGun

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (descr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.isOverheatedUnlimitedGun

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (descr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.isShellCalibration

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (descr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Ballistics and Shells, User Interface

### gui.shared.items_parameters.isTemperatureGun

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (descr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.isTwinGun

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (gun)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.isUnlimitedClipGun

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (gun)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.itervalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.old_div

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (a, b)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.shared.items_parameters - **IMPORTS** -> gui.shared.items_parameters.shell_params (Runtime module namespace reference)
- gui.shared.items_parameters.VehicleMechanicKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.shared.items_parameters - **IMPORTS** -> sys (Runtime module namespace reference)
- gui.shared.items_parameters - **IMPORTS** -> gui.shared.items_parameters.params_constants (Runtime module namespace reference)
- gui.shared.items_parameters - **IMPORTS** -> gui.shared.items_parameters.functions (Runtime module namespace reference)
- gui.shared.items_parameters - **IMPORTS** -> gui.shared.items_parameters.param_name_helper (Runtime module namespace reference)
- gui.shared.items_parameters - **IMPORTS** -> gui.shared.items_parameters.comparator (Runtime module namespace reference)
- gui.shared.items_parameters - **IMPORTS** -> gui.shared.items_parameters.base_params (Runtime module namespace reference)
- gui.shared.items_parameters - **IMPORTS** -> gui.shared.items_parameters.params_cache (Runtime module namespace reference)
- gui.shared.items_parameters - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.shared.items_parameters - **IMPORTS** -> gui.shared.items_parameters.params (Runtime module namespace reference)
- gui.shared.items_parameters - **IMPORTS** -> gui.shared.items_parameters.module_params (Runtime module namespace reference)
- gui.shared.items_parameters - **IMPORTS** -> gui.shared.items_parameters.shell_mechanics_helper (Runtime module namespace reference)
- gui.shared.items_parameters.StationaryReloadParams - **INHERITS** -> items.components.shared_components.GunMechanicsParams (Runtime class __bases__)
- gui.shared.items_parameters.StationaryReloadParams - **DECLARES_METHOD** -> gui.shared.items_parameters.StationaryReloadParams._applyMechanicsAttrs (Runtime class dictionary)
- gui.shared.items_parameters.StationaryReloadParams - **DECLARES_METHOD** -> gui.shared.items_parameters.StationaryReloadParams.getDefaultMechanicsMiscAttributes (Runtime class dictionary)
- gui.shared.items_parameters.StationaryReloadParams - **DECLARES_METHOD** -> gui.shared.items_parameters.StationaryReloadParams._readMechanicsParams (Runtime class dictionary)
- gui.shared.items_parameters - **IMPORTS** -> items.components.component_constants (Runtime module namespace reference)
- gui.shared.items_parameters - **IMPORTS** -> items.artefacts (Runtime module namespace reference)
- gui.shared.items_parameters - **IMPORTS** -> gui.shared.items_parameters.params_helper (Runtime module namespace reference)
- gui.shared.items_parameters - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- gui.shared.items_parameters - **IMPORTS** -> gui.shared.items_parameters.formatters (Runtime module namespace reference)
- gui.shared.items_parameters - **IMPORTS** -> gui.shared.items_parameters.bonus_helper (Runtime module namespace reference)
- gui.shared.items_parameters - **IMPORTS** -> gui.shared.items_parameters.xml_reader (Runtime module namespace reference)