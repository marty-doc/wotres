# gui.shared.items_parameters.params_cache

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.items_parameters.params_cache
- **Objects:** 81
- **Updated:** 2026-12-02 11:17:04

## Objects

### gui.shared.items_parameters.params_cache

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/items_parameters/params_cache.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 56, 
  "attribute_names": [
    "ACTION_TYPES", 
    "BonusTypes", 
    "CHASSIS_MECHANIC_DETECTORS", 
    "ENGINE_MECHANICS_BITS", 
    "ENGINE_MECHANIC_DETECTORS", 
    "EQUIPMENT_TYPES", 
    "GUN_MECHANICS_TO_RELOAD_TYPES", 
    "GUN_MECHANIC_DETECTORS", 
    "GUN_NORMAL", 
    "ITEM_TYPES", 
    "ParamsCacheData", 
    "PrecachedEquipment", 
    "PrecachedGun", 
    "PrecachedOptionalDevice", 
    "PrecachedShell", 
    "SoftException", 
    "VehicleDescrsCache", 
    "VehicleMechanicKeys", 
    "_ParamsCache", 
    "_getVehicleSuitablesByType", 
    "_getVehiclesWithoutCamouflage", 
    "_precacheChassis", 
    "_precacheEngines", 
    "_precacheEquipments", 
    "_precacheGuns", 
    "_precacheOptionalDevices", 
    "_precacheShells", 
    "_readCache", 
    "absolute_import", 
    "calcGunParams", 
    "calcShellParams", 
    "debugTime", 
    "defaultdict", 
    "g_paramsCache", 
    "getEquipmentParameters", 
    "getVehicleType", 
    "hasChassisMechanicBit", 
    "iteritems", 
    "itertools", 
    "itervalues", 
    "math", 
    "namedtuple", 
    "nations", 
    "partial", 
    "pdc", 
    "sys", 
    "typing", 
    "vehicles", 
    "viewitems", 
    "xml_reader"
  ]
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_cache.ACTION_TYPES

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

### gui.shared.items_parameters.params_cache.BonusTypes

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

### gui.shared.items_parameters.params_cache.EQUIPMENT_TYPES

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "battleAbilities", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "regular", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "battleBoosters", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "items.EQUIPMENT_TYPES"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_cache.GUN_MECHANICS_TO_RELOAD_TYPES

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "_OrderedDict__hardroot", 
      "type": "BWAutoImport._Link"
    }, 
    {
      "name": "_OrderedDict__root", 
      "type": "__builtin__.weakproxy"
    }, 
    {
      "name": "_OrderedDict__map", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "BWAutoImport.OrderedDict"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_cache.GUN_NORMAL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

4

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_cache.ITEM_TYPES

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

### gui.shared.items_parameters.params_cache.ParamsCacheData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ParamsCacheData(cache, wheeledChassisParams, noCamouflageVehicles, vehiclesCache)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "cache", 
    "noCamouflageVehicles", 
    "vehiclesCache", 
    "wheeledChassisParams"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Vehicle Customization, Detection and Visibility, User Interface, Vehicles

### gui.shared.items_parameters.params_cache.ParamsCacheData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_cache.ParamsCacheData"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_cache.ParamsCacheData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ParamsCacheData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_cache.ParamsCacheData"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_cache.ParamsCacheData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ParamsCacheData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_cache.ParamsCacheData"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_cache.ParamsCacheData.cache

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params_cache.ParamsCacheData"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_cache.ParamsCacheData.noCamouflageVehicles

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params_cache.ParamsCacheData"
}

**Additional Topics:** Vehicle Customization, Detection and Visibility, User Interface, Vehicles

### gui.shared.items_parameters.params_cache.ParamsCacheData.vehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params_cache.ParamsCacheData"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params_cache.ParamsCacheData.wheeledChassisParams

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params_cache.ParamsCacheData"
}

**Additional Topics:** User Interface, Vehicle Physics and Movement

### gui.shared.items_parameters.params_cache.PrecachedEquipment

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

PrecachedEquipment(nations, params)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "nations", 
    "params"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_cache.PrecachedEquipment._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_cache.PrecachedEquipment"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_cache.PrecachedEquipment._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new PrecachedEquipment object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_cache.PrecachedEquipment"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_cache.PrecachedEquipment._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new PrecachedEquipment object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_cache.PrecachedEquipment"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_cache.PrecachedEquipment.nations

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params_cache.PrecachedEquipment"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_cache.PrecachedEquipment.params

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params_cache.PrecachedEquipment"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_cache.PrecachedGun

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "clipVehicles", 
    "clipVehiclesNames", 
    "getReloadingType", 
    "getTurretsForVehicle", 
    "hasMechanic", 
    "hasMechanicForVehicle"
  ], 
  "bases": [
    "gui.shared.items_parameters.params_cache.PrecachedGun"
  ]
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_cache.PrecachedGun.clipVehicles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params_cache.PrecachedGun"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params_cache.PrecachedGun.clipVehiclesNames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params_cache.PrecachedGun"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params_cache.PrecachedGun.getReloadingType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_cache.PrecachedGun"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_cache.PrecachedGun.getTurretsForVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_cache.PrecachedGun"
}

**Additional Topics:** User Interface, Turrets and Guns, Vehicles

### gui.shared.items_parameters.params_cache.PrecachedGun.hasMechanic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanic)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_cache.PrecachedGun"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_cache.PrecachedGun.hasMechanicForVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanic, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_cache.PrecachedGun"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params_cache.PrecachedOptionalDevice

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

PrecachedOptionalDevice(weight, nations)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "nations", 
    "weight"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.shared.items_parameters.params_cache.PrecachedOptionalDevice._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_cache.PrecachedOptionalDevice"
}

### gui.shared.items_parameters.params_cache.PrecachedOptionalDevice._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new PrecachedOptionalDevice object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_cache.PrecachedOptionalDevice"
}

### gui.shared.items_parameters.params_cache.PrecachedOptionalDevice._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new PrecachedOptionalDevice object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_cache.PrecachedOptionalDevice"
}

### gui.shared.items_parameters.params_cache.PrecachedOptionalDevice.nations

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params_cache.PrecachedOptionalDevice"
}

### gui.shared.items_parameters.params_cache.PrecachedOptionalDevice.weight

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params_cache.PrecachedOptionalDevice"
}

### gui.shared.items_parameters.params_cache.PrecachedShell

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

PrecachedShell(guns, params)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "guns", 
    "params"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Ballistics and Shells, User Interface

### gui.shared.items_parameters.params_cache.PrecachedShell._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_cache.PrecachedShell"
}

**Additional Topics:** Ballistics and Shells, User Interface

### gui.shared.items_parameters.params_cache.PrecachedShell._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new PrecachedShell object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_cache.PrecachedShell"
}

**Additional Topics:** Ballistics and Shells, User Interface

### gui.shared.items_parameters.params_cache.PrecachedShell._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new PrecachedShell object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_cache.PrecachedShell"
}

**Additional Topics:** Ballistics and Shells, User Interface

### gui.shared.items_parameters.params_cache.PrecachedShell.guns

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params_cache.PrecachedShell"
}

**Additional Topics:** Ballistics and Shells, User Interface

### gui.shared.items_parameters.params_cache.PrecachedShell.params

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params_cache.PrecachedShell"
}

**Additional Topics:** Ballistics and Shells, User Interface

### gui.shared.items_parameters.params_cache.SoftException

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

### gui.shared.items_parameters.params_cache.VehicleDescrsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_local", 
    "clear", 
    "generator", 
    "load"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.items_parameters.params_cache.VehicleDescrsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_cache.VehicleDescrsCache"
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.items_parameters.params_cache.VehicleDescrsCache.generator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_cache.VehicleDescrsCache"
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.items_parameters.params_cache.VehicleDescrsCache.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_cache.VehicleDescrsCache"
}

**Additional Topics:** Vehicles, User Interface

### gui.shared.items_parameters.params_cache.VehicleMechanicKeys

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

### gui.shared.items_parameters.params_cache._ParamsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_ParamsCache__bonuses", 
    "_ParamsCache__cache", 
    "_ParamsCache__noCamouflageVehicles", 
    "_ParamsCache__simplifiedParamsCoefficients", 
    "_ParamsCache__wheeledChassisParams", 
    "getBonuses", 
    "getCompatibleArtefacts", 
    "getComponentVehiclesNames", 
    "getGunReloadingSystemType", 
    "getPrecachedParameters", 
    "getSimplifiedCoefficients", 
    "getVehiclesWithoutCamouflage", 
    "getWheeledChassisAxleLockAngles", 
    "hasChassisMechanic", 
    "hasEngineMechanic", 
    "hasGunMechanic", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_cache._ParamsCache.getBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_cache._ParamsCache"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_cache._ParamsCache.getCompatibleArtefacts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_cache._ParamsCache"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_cache._ParamsCache.getComponentVehiclesNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeCompactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_cache._ParamsCache"
}

**Additional Topics:** User Interface, Entities and Components, Vehicles

### gui.shared.items_parameters.params_cache._ParamsCache.getGunReloadingSystemType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_cache._ParamsCache"
}

**Additional Topics:** User Interface, Platform and System Integration, Turrets and Guns

### gui.shared.items_parameters.params_cache._ParamsCache.getPrecachedParameters

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_cache._ParamsCache"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_cache._ParamsCache.getSimplifiedCoefficients

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_cache._ParamsCache"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_cache._ParamsCache.getVehiclesWithoutCamouflage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_cache._ParamsCache"
}

**Additional Topics:** Vehicle Customization, Detection and Visibility, User Interface, Vehicles

### gui.shared.items_parameters.params_cache._ParamsCache.getWheeledChassisAxleLockAngles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_cache._ParamsCache"
}

**Additional Topics:** User Interface, Vehicle Physics and Movement

### gui.shared.items_parameters.params_cache._ParamsCache.hasChassisMechanic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD, mechanic)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_cache._ParamsCache"
}

**Additional Topics:** User Interface, Vehicle Physics and Movement

### gui.shared.items_parameters.params_cache._ParamsCache.hasEngineMechanic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD, mechanic)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_cache._ParamsCache"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_cache._ParamsCache.hasGunMechanic

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_cache._ParamsCache"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_cache._ParamsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_cache._ParamsCache"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_cache._getVehicleSuitablesByType

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params_cache._getVehiclesWithoutCamouflage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Detection and Visibility, User Interface, Vehicles

### gui.shared.items_parameters.params_cache._precacheChassis

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicle Physics and Movement

### gui.shared.items_parameters.params_cache._precacheEngines

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_cache._precacheEquipments

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_cache._precacheGuns

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_cache._precacheOptionalDevices

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.shared.items_parameters.params_cache._precacheShells

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Ballistics and Shells, User Interface

### gui.shared.items_parameters.params_cache._readCache

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehiclesCache)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_cache.calcGunParams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (gunDescr, descriptors)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_cache.calcShellParams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (descriptors)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Ballistics and Shells, User Interface

### gui.shared.items_parameters.params_cache.debugTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.shared.items_parameters.params_cache.defaultdict

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.shared.items_parameters.params_cache.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.params_cache.defaultdict"
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_cache.getEquipmentParameters

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eqpDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_cache.getVehicleType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (compactDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.items_parameters.params_cache.hasChassisMechanicBit

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (mask, mechanic)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicle Physics and Movement

### gui.shared.items_parameters.params_cache.iteritems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_cache.itervalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_cache.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_cache.partial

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

**Additional Topics:** User Interface

### gui.shared.items_parameters.params_cache.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.shared.items_parameters.params_cache.PrecachedOptionalDevice - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.shared.items_parameters.params_cache.PrecachedOptionalDevice - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params_cache.PrecachedOptionalDevice.weight (Runtime property descriptor)
- gui.shared.items_parameters.params_cache.PrecachedOptionalDevice - **DECLARES_METHOD** -> gui.shared.items_parameters.params_cache.PrecachedOptionalDevice._make (Runtime class dictionary)
- gui.shared.items_parameters.params_cache.PrecachedOptionalDevice - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params_cache.PrecachedOptionalDevice.nations (Runtime property descriptor)
- gui.shared.items_parameters.params_cache.PrecachedOptionalDevice - **DECLARES_METHOD** -> gui.shared.items_parameters.params_cache.PrecachedOptionalDevice._replace (Runtime class dictionary)
- gui.shared.items_parameters.params_cache.PrecachedOptionalDevice - **DECLARES_METHOD** -> gui.shared.items_parameters.params_cache.PrecachedOptionalDevice._asdict (Runtime class dictionary)
- gui.shared.items_parameters.params_cache.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.params_cache - **EXPOSES_RUNTIME_INSTANCE** -> BWAutoImport.OrderedDict (Instance found in module global namespace)
- gui.shared.items_parameters.params_cache.VehicleMechanicKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.params_cache.PrecachedGun - **INHERITS** -> gui.shared.items_parameters.params_cache.PrecachedGun (Runtime class __bases__)
- gui.shared.items_parameters.params_cache.PrecachedGun - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params_cache.PrecachedGun.clipVehiclesNames (Runtime property descriptor)
- gui.shared.items_parameters.params_cache.PrecachedGun - **DECLARES_METHOD** -> gui.shared.items_parameters.params_cache.PrecachedGun.hasMechanicForVehicle (Runtime class dictionary)
- gui.shared.items_parameters.params_cache.PrecachedGun - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params_cache.PrecachedGun.clipVehicles (Runtime property descriptor)
- gui.shared.items_parameters.params_cache.PrecachedGun - **DECLARES_METHOD** -> gui.shared.items_parameters.params_cache.PrecachedGun.getTurretsForVehicle (Runtime class dictionary)
- gui.shared.items_parameters.params_cache.PrecachedGun - **DECLARES_METHOD** -> gui.shared.items_parameters.params_cache.PrecachedGun.hasMechanic (Runtime class dictionary)
- gui.shared.items_parameters.params_cache.PrecachedGun - **DECLARES_METHOD** -> gui.shared.items_parameters.params_cache.PrecachedGun.getReloadingType (Runtime class dictionary)
- gui.shared.items_parameters.params_cache._ParamsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.params_cache._ParamsCache - **DECLARES_METHOD** -> gui.shared.items_parameters.params_cache._ParamsCache.hasChassisMechanic (Runtime class dictionary)
- gui.shared.items_parameters.params_cache._ParamsCache - **DECLARES_METHOD** -> gui.shared.items_parameters.params_cache._ParamsCache.getSimplifiedCoefficients (Runtime class dictionary)
- gui.shared.items_parameters.params_cache._ParamsCache - **DECLARES_METHOD** -> gui.shared.items_parameters.params_cache._ParamsCache.getBonuses (Runtime class dictionary)
- gui.shared.items_parameters.params_cache._ParamsCache - **DECLARES_METHOD** -> gui.shared.items_parameters.params_cache._ParamsCache.getCompatibleArtefacts (Runtime class dictionary)
- gui.shared.items_parameters.params_cache._ParamsCache - **DECLARES_METHOD** -> gui.shared.items_parameters.params_cache._ParamsCache.getVehiclesWithoutCamouflage (Runtime class dictionary)
- gui.shared.items_parameters.params_cache._ParamsCache - **DECLARES_METHOD** -> gui.shared.items_parameters.params_cache._ParamsCache.getComponentVehiclesNames (Runtime class dictionary)
- gui.shared.items_parameters.params_cache._ParamsCache - **DECLARES_METHOD** -> gui.shared.items_parameters.params_cache._ParamsCache.getPrecachedParameters (Runtime class dictionary)
- gui.shared.items_parameters.params_cache._ParamsCache - **DECLARES_METHOD** -> gui.shared.items_parameters.params_cache._ParamsCache.hasEngineMechanic (Runtime class dictionary)
- gui.shared.items_parameters.params_cache._ParamsCache - **DECLARES_METHOD** -> gui.shared.items_parameters.params_cache._ParamsCache.init (Runtime class dictionary)
- gui.shared.items_parameters.params_cache._ParamsCache - **DECLARES_METHOD** -> gui.shared.items_parameters.params_cache._ParamsCache.hasGunMechanic (Runtime class dictionary)
- gui.shared.items_parameters.params_cache._ParamsCache - **DECLARES_METHOD** -> gui.shared.items_parameters.params_cache._ParamsCache.getWheeledChassisAxleLockAngles (Runtime class dictionary)
- gui.shared.items_parameters.params_cache._ParamsCache - **DECLARES_METHOD** -> gui.shared.items_parameters.params_cache._ParamsCache.getGunReloadingSystemType (Runtime class dictionary)
- gui.shared.items_parameters.params_cache.BonusTypes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.params_cache - **IMPORTS** -> itertools (Runtime module namespace reference)
- gui.shared.items_parameters.params_cache - **EXPOSES_RUNTIME_INSTANCE** -> items.EQUIPMENT_TYPES (Instance found in module global namespace)
- gui.shared.items_parameters.params_cache - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.shared.items_parameters.params_cache - **IMPORTS** -> math (Runtime module namespace reference)
- gui.shared.items_parameters.params_cache.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.shared.items_parameters.params_cache.defaultdict - **DECLARES_METHOD** -> gui.shared.items_parameters.params_cache.defaultdict.copy (Runtime class dictionary)
- gui.shared.items_parameters.params_cache.ParamsCacheData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.shared.items_parameters.params_cache.ParamsCacheData - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params_cache.ParamsCacheData.noCamouflageVehicles (Runtime property descriptor)
- gui.shared.items_parameters.params_cache.ParamsCacheData - **DECLARES_METHOD** -> gui.shared.items_parameters.params_cache.ParamsCacheData._make (Runtime class dictionary)
- gui.shared.items_parameters.params_cache.ParamsCacheData - **DECLARES_METHOD** -> gui.shared.items_parameters.params_cache.ParamsCacheData._replace (Runtime class dictionary)
- gui.shared.items_parameters.params_cache.ParamsCacheData - **DECLARES_METHOD** -> gui.shared.items_parameters.params_cache.ParamsCacheData._asdict (Runtime class dictionary)
- gui.shared.items_parameters.params_cache.ParamsCacheData - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params_cache.ParamsCacheData.vehiclesCache (Runtime property descriptor)
- gui.shared.items_parameters.params_cache.ParamsCacheData - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params_cache.ParamsCacheData.wheeledChassisParams (Runtime property descriptor)
- gui.shared.items_parameters.params_cache.ParamsCacheData - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params_cache.ParamsCacheData.cache (Runtime property descriptor)
- gui.shared.items_parameters.params_cache - **IMPORTS** -> sys (Runtime module namespace reference)
- gui.shared.items_parameters.params_cache.VehicleDescrsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.params_cache.VehicleDescrsCache - **DECLARES_METHOD** -> gui.shared.items_parameters.params_cache.VehicleDescrsCache.load (Runtime class dictionary)
- gui.shared.items_parameters.params_cache.VehicleDescrsCache - **DECLARES_METHOD** -> gui.shared.items_parameters.params_cache.VehicleDescrsCache.generator (Runtime class dictionary)
- gui.shared.items_parameters.params_cache.VehicleDescrsCache - **DECLARES_METHOD** -> gui.shared.items_parameters.params_cache.VehicleDescrsCache.clear (Runtime class dictionary)
- gui.shared.items_parameters.params_cache.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.shared.items_parameters.params_cache.PrecachedEquipment - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.shared.items_parameters.params_cache.PrecachedEquipment - **DECLARES_METHOD** -> gui.shared.items_parameters.params_cache.PrecachedEquipment._make (Runtime class dictionary)
- gui.shared.items_parameters.params_cache.PrecachedEquipment - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params_cache.PrecachedEquipment.nations (Runtime property descriptor)
- gui.shared.items_parameters.params_cache.PrecachedEquipment - **DECLARES_METHOD** -> gui.shared.items_parameters.params_cache.PrecachedEquipment._replace (Runtime class dictionary)
- gui.shared.items_parameters.params_cache.PrecachedEquipment - **DECLARES_METHOD** -> gui.shared.items_parameters.params_cache.PrecachedEquipment._asdict (Runtime class dictionary)
- gui.shared.items_parameters.params_cache.PrecachedEquipment - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params_cache.PrecachedEquipment.params (Runtime property descriptor)
- gui.shared.items_parameters.params_cache - **IMPORTS** -> gui.shared.items_parameters.xml_reader (Runtime module namespace reference)
- gui.shared.items_parameters.params_cache.PrecachedShell - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.shared.items_parameters.params_cache.PrecachedShell - **DECLARES_METHOD** -> gui.shared.items_parameters.params_cache.PrecachedShell._make (Runtime class dictionary)
- gui.shared.items_parameters.params_cache.PrecachedShell - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params_cache.PrecachedShell.guns (Runtime property descriptor)
- gui.shared.items_parameters.params_cache.PrecachedShell - **DECLARES_METHOD** -> gui.shared.items_parameters.params_cache.PrecachedShell._replace (Runtime class dictionary)
- gui.shared.items_parameters.params_cache.PrecachedShell - **DECLARES_METHOD** -> gui.shared.items_parameters.params_cache.PrecachedShell._asdict (Runtime class dictionary)
- gui.shared.items_parameters.params_cache.PrecachedShell - **DECLARES_PROPERTY** -> gui.shared.items_parameters.params_cache.PrecachedShell.params (Runtime property descriptor)
- gui.shared.items_parameters.params_cache - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- gui.shared.items_parameters.params_cache - **IMPORTS** -> nations (Runtime module namespace reference)
- gui.shared.items_parameters.params_cache - **EXPOSES_RUNTIME_INSTANCE** -> items.ITEM_TYPES (Instance found in module global namespace)
- gui.shared.items_parameters.params_cache - **IMPORTS** -> persistent_data_cache_common (Runtime module namespace reference)