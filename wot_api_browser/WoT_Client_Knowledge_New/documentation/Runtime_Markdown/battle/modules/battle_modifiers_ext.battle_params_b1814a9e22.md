# battle_modifiers_ext.battle_params

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/battle_modifiers_ext.battle_params
- **Objects:** 74
- **Updated:** 2026-12-02 10:57:30

## Objects

### battle_modifiers_ext.battle_params

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_modifiers/scripts/common/battle_modifiers_ext/battle_params.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "Any", 
    "BATTLE_PARAMS_XML_PATH", 
    "BaseBattleParam", 
    "BaseClientParamData", 
    "BattleParam", 
    "BattleParamStub", 
    "BattleParams", 
    "BattleParamsCache", 
    "ClientDomain", 
    "ClientParamData", 
    "DataType", 
    "DefaultClientParamData", 
    "FakeBattleParam", 
    "FakeClientParamData", 
    "IS_CLIENT", 
    "ModifierDomain", 
    "ModifierScope", 
    "Optional", 
    "PhysicalType", 
    "ResMgr", 
    "Serializable", 
    "Set", 
    "SoftException", 
    "TYPE_CHECKING", 
    "Tuple", 
    "Union", 
    "UseType", 
    "_ERR_TEMPLATE", 
    "absolute_import", 
    "g_cache", 
    "init", 
    "listvalues", 
    "readRestrictions", 
    "registerParamAppliers", 
    "registerParamReaders", 
    "viewitems"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_params.Any

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_params.BATTLE_PARAMS_XML_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

scripts/item_defs/battle_params.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, File System and Packages

### battle_modifiers_ext.battle_params.BaseBattleParam

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "clientData", 
    "domain", 
    "id", 
    "isHashable", 
    "scope"
  ], 
  "bases": [
    "battle_modifiers_ext.battle_modifier.modifier_helpers.Serializable"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_params.BaseBattleParam.isHashable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_params.BaseBattleParam"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_params.BaseClientParamData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "domain", 
    "physicalType", 
    "resName", 
    "useTypes"
  ], 
  "bases": [
    "battle_modifiers_ext.battle_modifier.modifier_helpers.Serializable"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### battle_modifiers_ext.battle_params.BattleParam

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_initFromConfig", 
    "dataType", 
    "isHashable", 
    "maxValue", 
    "minValue", 
    "readClientData", 
    "readDataType", 
    "readDomain", 
    "readId", 
    "readScope", 
    "validators"
  ], 
  "bases": [
    "battle_modifiers_ext.battle_params.BaseBattleParam"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_params.BattleParam._initFromConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, config, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_params.BattleParam"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battle_modifiers_ext.battle_params.BattleParam.isHashable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_params.BattleParam"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_params.BattleParam.readClientData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (config)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_params.BattleParam"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### battle_modifiers_ext.battle_params.BattleParam.readDataType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (config)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_params.BattleParam"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_params.BattleParam.readDomain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (config)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_params.BattleParam"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_params.BattleParam.readId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (config)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_params.BattleParam"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_params.BattleParam.readScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (config)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_params.BattleParam"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_params.BattleParamStub

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_initFromConfig"
  ], 
  "bases": [
    "battle_modifiers_ext.battle_params.BaseBattleParam"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_params.BattleParamStub._initFromConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, config, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_params.BattleParamStub"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battle_modifiers_ext.battle_params.BattleParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 114, 
  "attribute_names": [
    "AIMING_TIME", 
    "ALL", 
    "AMMO_BAY_HEALTH", 
    "ARMOR_DAMAGE_FIRST", 
    "ARMOR_DAMAGE_LAST", 
    "ARMOR_SPALLS_ARMOR_DAMAGE_FIRST", 
    "ARMOR_SPALLS_ARMOR_DAMAGE_LAST", 
    "ARMOR_SPALLS_CONE_ANGLE", 
    "ARMOR_SPALLS_DAMAGE_ABSORPTION", 
    "ARMOR_SPALLS_DEVICE_DAMAGE_FIRST", 
    "ARMOR_SPALLS_DEVICE_DAMAGE_LAST", 
    "ARMOR_SPALLS_IMPACT_RADIUS", 
    "AUTORELOAD_TIME", 
    "AUTO_SHOOT_DISPERSION_PER_SHOT", 
    "AUTO_SHOOT_MAX_SHOT_DISPERSION_FACTOR", 
    "BATTLE_LENGTH", 
    "BK_MAX_SPEED", 
    "BONUS_CAPS_OVERRIDES", 
    "BURST_INTERVAL", 
    "CALIBER_TO_EXPLOSION_RADIUS", 
    "CHANGE_SHELL_TYPE", 
    "CHASSIS_DECALS", 
    "CHASSIS_HEALTH", 
    "CLIP_INTERVAL", 
    "CRYSTAL_REWARDS", 
    "DAMAGE_INTERPOLATION_DIST_FIRST", 
    "DAMAGE_INTERPOLATION_DIST_LAST", 
    "DAMAGE_RANDOMIZATION", 
    "DAMAGE_RANDOMIZATION_TYPE", 
    "DESTRUCTION_EFFECT", 
    "DEVICE_DAMAGE_FIRST", 
    "DEVICE_DAMAGE_LAST", 
    "DIRT_RELEASE_RATE", 
    "DISP_FACTOR_AFTER_SHOT", 
    "DISP_FACTOR_CHASSIS_MOVEMENT", 
    "DISP_FACTOR_CHASSIS_ROTATION", 
    "DISP_FACTOR_TURRET_ROTATION", 
    "DISP_FACTOR_WHILE_GUN_DAMAGED", 
    "DIVING_DESTRUCTION_DELAY", 
    "DYNAMIC", 
    "ENGINE_FIRE_FACTOR", 
    "ENGINE_HEALTH", 
    "ENGINE_POWER", 
    "ENGINE_SOUNDS", 
    "ENV_CHASSIS_DAMAGE", 
    "ENV_HULL_DAMAGE", 
    "ENV_MODULE_DAMAGE_CHANCE", 
    "ENV_TANKMAN_DAMAGE_CHANCE", 
    "EQUIPMENT_COOLDOWN", 
    "EXHAUST_EFFECTS", 
    "FAKE_MODIFIER", 
    "FORCED_RELOAD_TIME", 
    "FUEL_TANK_HEALTH", 
    "FULL_DESTRUCTION_EFFECT", 
    "FWD_FRICTION", 
    "FW_MAX_SPEED", 
    "GOLD_RESERVE_GAINS", 
    "GRAVITY_FACTOR", 
    "GUN_EFFECTS", 
    "GUN_HEALTH", 
    "GUN_MAIN_PREFAB", 
    "GUN_PREFAB_EFFECTS", 
    "GUN_ROTATION_SPEED", 
    "INVISIBILITY_FACTOR_AT_SHOT", 
    "INVISIBILITY_ON_MOVE", 
    "INVISIBILITY_ON_STILL", 
    "MAX_DIRT", 
    "MODE_CREDITS_FACTOR", 
    "NORMALIZATION_ANGLE", 
    "PIERCING_POWER_FIRST", 
    "PIERCING_POWER_INTERPOLATION_DIST_FIRST", 
    "PIERCING_POWER_INTERPOLATION_DIST_LAST", 
    "PIERCING_POWER_LAST", 
    "PIERCING_POWER_RANDOMIZATION", 
    "PIERCING_POWER_RANDOMIZATION_TYPE", 
    "POSTMORTEM_OVERRIDES", 
    "RADIO_DISTANCE", 
    "RELOAD_TIME", 
    "REPAIR_SPEED", 
    "RICOCHET_ANGLE", 
    "ROOT_PREFABS_MECHANIC_EFFECTS", 
    "ROTATION_SPEED_ON_MOVE", 
    "ROTATION_SPEED_ON_STILL", 
    "SHELL_GRAVITY", 
    "SHELL_SPEED", 
    "SHELL_STUN", 
    "SHOT_DISPERSION_RADIUS", 
    "SHOT_EFFECTS", 
    "SHOT_PREFAB_EFFECTS", 
    "SIDE_FRICTION", 
    "SOUND_NOTIFICATIONS", 
    "STUN_FACTOR_ENGINE_POWER", 
    "STUN_FACTOR_MAX_SPEED", 
    "STUN_FACTOR_TURRET_TRAVERSE", 
    "STUN_FACTOR_VEHICLE_ROTATION_SPEED", 
    "SURVEYING_DEVICE_HEALTH", 
    "TURRET_PRESSURE_DAMAGE", 
    "TURRET_RAMMING_DAMAGE", 
    "TURRET_ROTATION_SPEED", 
    "TURRET_ROTATOR_HEALTH", 
    "TWIN_GUN_RELOAD_TIME", 
    "VEHICLE_AOI_RADIUS", 
    "VEHICLE_HEALTH", 
    "VEHICLE_PRESSURE_DAMAGE", 
    "VEHICLE_RAMMING_DAMAGE", 
    "VISION_MAX_RADIUS", 
    "VISION_MIN_RADIUS", 
    "VISION_RADIUS", 
    "VISION_TIME", 
    "VSE_MODIFIER"
  ], 
  "bases": [
    "future.types.newobject.newobject"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_params.BattleParamsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_BattleParamsCache__initFromConfig", 
    "_BattleParamsCache__params", 
    "get"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_params.BattleParamsCache._BattleParamsCache__initFromConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_params.BattleParamsCache"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battle_modifiers_ext.battle_params.BattleParamsCache.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_params.BattleParamsCache"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_params.ClientDomain

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "ACCURACY", 
    "ALL", 
    "ARMOR_PIERCING", 
    "BATTLE_PARAMS", 
    "CONCEALMENT", 
    "DAMAGE_DEALING", 
    "MOBILITY", 
    "RANDOMIZATION", 
    "SUSTAINING", 
    "UNDEFINED", 
    "VISIBILITY", 
    "VITALITY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### battle_modifiers_ext.battle_params.ClientParamData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_ClientParamData__readDomain", 
    "_ClientParamData__readPhysicalType", 
    "_initFromConfig", 
    "_readResName", 
    "_readUseTypes"
  ], 
  "bases": [
    "battle_modifiers_ext.battle_params.BaseClientParamData"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### battle_modifiers_ext.battle_params.ClientParamData._ClientParamData__readDomain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (tName, useTypes, dataSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_params.ClientParamData"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### battle_modifiers_ext.battle_params.ClientParamData._ClientParamData__readPhysicalType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (tName, dataSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_params.ClientParamData"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### battle_modifiers_ext.battle_params.ClientParamData._initFromConfig

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_params.ClientParamData"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration

### battle_modifiers_ext.battle_params.ClientParamData._readResName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, techName, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_params.ClientParamData"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### battle_modifiers_ext.battle_params.ClientParamData._readUseTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (tName, physicalType, dataSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_params.ClientParamData"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### battle_modifiers_ext.battle_params.DataType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ALL", 
    "DICT", 
    "FLOAT", 
    "HASHABLE_DICT", 
    "HASHABLE_TYPES", 
    "ID_TO_NAME", 
    "INT", 
    "NAMES", 
    "NAME_TO_ID", 
    "STRING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_params.DefaultClientParamData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_initFromConfig", 
    "_initFromDescr"
  ], 
  "bases": [
    "battle_modifiers_ext.battle_params.BaseClientParamData"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### battle_modifiers_ext.battle_params.DefaultClientParamData._initFromConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, source, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_params.DefaultClientParamData"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration

### battle_modifiers_ext.battle_params.DefaultClientParamData._initFromDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_params.DefaultClientParamData"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### battle_modifiers_ext.battle_params.FakeBattleParam

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_FakeBattleParam__descr", 
    "_FakeBattleParam__initialize", 
    "_FakeBattleParam__makeDescr", 
    "_initFromConfig", 
    "_initFromDescr", 
    "descr"
  ], 
  "bases": [
    "battle_modifiers_ext.battle_params.BaseBattleParam"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_params.FakeBattleParam._FakeBattleParam__initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, source)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_params.FakeBattleParam"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_params.FakeBattleParam._FakeBattleParam__makeDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_params.FakeBattleParam"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_params.FakeBattleParam._initFromConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, config, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_params.FakeBattleParam"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battle_modifiers_ext.battle_params.FakeBattleParam._initFromDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_params.FakeBattleParam"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_params.FakeBattleParam.descr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_params.FakeBattleParam"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_params.FakeClientParamData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_FakeClientParamData__descr", 
    "_FakeClientParamData__getUseTypes", 
    "_FakeClientParamData__makeDescr", 
    "_initFromDescr", 
    "_readResName", 
    "_readUseTypes", 
    "descr"
  ], 
  "bases": [
    "battle_modifiers_ext.battle_params.ClientParamData"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### battle_modifiers_ext.battle_params.FakeClientParamData._FakeClientParamData__getUseTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_params.FakeClientParamData"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### battle_modifiers_ext.battle_params.FakeClientParamData._FakeClientParamData__makeDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_params.FakeClientParamData"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### battle_modifiers_ext.battle_params.FakeClientParamData._initFromDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_params.FakeClientParamData"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### battle_modifiers_ext.battle_params.FakeClientParamData._readResName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, techName, config)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_params.FakeClientParamData"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### battle_modifiers_ext.battle_params.FakeClientParamData._readUseTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tName, physicalType, dataSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_params.FakeClientParamData"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### battle_modifiers_ext.battle_params.FakeClientParamData.descr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_params.FakeClientParamData"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### battle_modifiers_ext.battle_params.IS_CLIENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### battle_modifiers_ext.battle_params.ModifierDomain

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "ALL", 
    "CHASSIS", 
    "COMMON", 
    "CONSTANTS", 
    "DEFAULT", 
    "ENGINE", 
    "FAKE", 
    "GUN", 
    "GUN_COMPONENTS", 
    "HULL", 
    "ID_TO_NAME", 
    "NAMES", 
    "NAME_TO_ID", 
    "PHYSICS", 
    "RADIO", 
    "SHELL", 
    "SHELL_COMPONENTS", 
    "SHELL_TYPE", 
    "SHOT", 
    "SHOT_COMPONENTS", 
    "TURRET", 
    "TURRET_COMPONENTS", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEH_TYPE", 
    "VEH_TYPE_COMPONENTS", 
    "VSE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_params.ModifierScope

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ALL", 
    "BASE", 
    "BATTLE", 
    "CELL", 
    "CLIENT", 
    "FULL", 
    "HANGAR", 
    "ID_TO_NAME", 
    "NAMES", 
    "NAME_TO_ID", 
    "POST_BATTLE"
  ], 
  "bases": [
    "future.types.newobject.newobject"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_params.Optional

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_params.PhysicalType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "ALL", 
    "DEGREES", 
    "DEGREES_PER_SECOND", 
    "DEVIATION", 
    "HIT_POINTS", 
    "HORSEPOWER", 
    "ID_TO_NAME", 
    "KILOMETERS_PER_HOUR", 
    "LOGIC", 
    "METERS", 
    "METERS_PER_SECOND", 
    "METER_PER_SECOND_SQUARED", 
    "MILLIMETERS", 
    "MINUTES", 
    "NAMES", 
    "NAME_TO_ID", 
    "PROBABILITY", 
    "RADIANS", 
    "RADIANS_PER_SECOND", 
    "SECONDS", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_params.ResMgr

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "addToCache", 
    "findFirstPathOccurrence", 
    "isInCache", 
    "openSection", 
    "purge"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battle_modifiers_ext.battle_params.ResMgr.addToCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ftPath, xml)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_params.ResMgr"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battle_modifiers_ext.battle_params.ResMgr.findFirstPathOccurrence

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_params.ResMgr"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### battle_modifiers_ext.battle_params.ResMgr.isInCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (filePath)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_params.ResMgr"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battle_modifiers_ext.battle_params.ResMgr.openSection

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_params.ResMgr"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, File System and Packages, XML and Game Configuration

### battle_modifiers_ext.battle_params.ResMgr.purge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_params.ResMgr"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battle_modifiers_ext.battle_params.Serializable

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_initFromConfig", 
    "_initFromDescr", 
    "descr"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_params.Serializable._initFromConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, source, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_params.Serializable"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battle_modifiers_ext.battle_params.Serializable._initFromDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_params.Serializable"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_params.Serializable.descr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_params.Serializable"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_params.Set

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.set", 
    "typing.MutableSet"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_params.Set._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_params.Set"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_params.SoftException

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### battle_modifiers_ext.battle_params.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_params.Tuple

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_params.Tuple._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_params.Tuple"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_params.Union

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_params.UseType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ADD", 
    "ALL", 
    "ALL_WITH_UNDEFINED", 
    "DIMENSIONAL_TYPES", 
    "ID_TO_NAME", 
    "MUL", 
    "NAMES", 
    "NAME_TO_ID", 
    "NON_DIMENSIONAL_TYPES", 
    "UNDEFINED", 
    "VAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_params._ERR_TEMPLATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

[BattleParams] {} for param '{}'

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_params.init

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_params.listvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_params.readRestrictions

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_params.registerParamAppliers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (paramId, dataType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_params.registerParamReaders

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (paramId, dataType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_params.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- battle_modifiers_ext.battle_params.ModifierScope - **INHERITS** -> future.types.newobject.newobject (Runtime class __bases__)
- battle_modifiers_ext.battle_params.PhysicalType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.battle_params.BattleParams - **INHERITS** -> future.types.newobject.newobject (Runtime class __bases__)
- battle_modifiers_ext.battle_params.BaseBattleParam - **INHERITS** -> battle_modifiers_ext.battle_modifier.modifier_helpers.Serializable (Runtime class __bases__)
- battle_modifiers_ext.battle_params.BaseBattleParam - **DECLARES_METHOD** -> battle_modifiers_ext.battle_params.BaseBattleParam.isHashable (Runtime class dictionary)
- battle_modifiers_ext.battle_params.ClientDomain - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.battle_params.BattleParam - **INHERITS** -> battle_modifiers_ext.battle_params.BaseBattleParam (Runtime class __bases__)
- battle_modifiers_ext.battle_params.BattleParam - **DECLARES_METHOD** -> battle_modifiers_ext.battle_params.BattleParam.readDataType (Runtime class dictionary)
- battle_modifiers_ext.battle_params.BattleParam - **DECLARES_METHOD** -> battle_modifiers_ext.battle_params.BattleParam.readId (Runtime class dictionary)
- battle_modifiers_ext.battle_params.BattleParam - **DECLARES_METHOD** -> battle_modifiers_ext.battle_params.BattleParam.isHashable (Runtime class dictionary)
- battle_modifiers_ext.battle_params.BattleParam - **DECLARES_METHOD** -> battle_modifiers_ext.battle_params.BattleParam.readClientData (Runtime class dictionary)
- battle_modifiers_ext.battle_params.BattleParam - **DECLARES_METHOD** -> battle_modifiers_ext.battle_params.BattleParam._initFromConfig (Runtime class dictionary)
- battle_modifiers_ext.battle_params.BattleParam - **DECLARES_METHOD** -> battle_modifiers_ext.battle_params.BattleParam.readScope (Runtime class dictionary)
- battle_modifiers_ext.battle_params.BattleParam - **DECLARES_METHOD** -> battle_modifiers_ext.battle_params.BattleParam.readDomain (Runtime class dictionary)
- battle_modifiers_ext.battle_params.FakeBattleParam - **INHERITS** -> battle_modifiers_ext.battle_params.BaseBattleParam (Runtime class __bases__)
- battle_modifiers_ext.battle_params.FakeBattleParam - **DECLARES_METHOD** -> battle_modifiers_ext.battle_params.FakeBattleParam.descr (Runtime class dictionary)
- battle_modifiers_ext.battle_params.FakeBattleParam - **DECLARES_METHOD** -> battle_modifiers_ext.battle_params.FakeBattleParam._initFromDescr (Runtime class dictionary)
- battle_modifiers_ext.battle_params.FakeBattleParam - **DECLARES_METHOD** -> battle_modifiers_ext.battle_params.FakeBattleParam._FakeBattleParam__makeDescr (Runtime class dictionary)
- battle_modifiers_ext.battle_params.FakeBattleParam - **DECLARES_METHOD** -> battle_modifiers_ext.battle_params.FakeBattleParam._FakeBattleParam__initialize (Runtime class dictionary)
- battle_modifiers_ext.battle_params.FakeBattleParam - **DECLARES_METHOD** -> battle_modifiers_ext.battle_params.FakeBattleParam._initFromConfig (Runtime class dictionary)
- battle_modifiers_ext.battle_params.ResMgr - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.battle_params.ResMgr - **DECLARES_METHOD** -> battle_modifiers_ext.battle_params.ResMgr.isInCache (Runtime class dictionary)
- battle_modifiers_ext.battle_params.ResMgr - **DECLARES_METHOD** -> battle_modifiers_ext.battle_params.ResMgr.findFirstPathOccurrence (Runtime class dictionary)
- battle_modifiers_ext.battle_params.ResMgr - **DECLARES_METHOD** -> battle_modifiers_ext.battle_params.ResMgr.openSection (Runtime class dictionary)
- battle_modifiers_ext.battle_params.ResMgr - **DECLARES_METHOD** -> battle_modifiers_ext.battle_params.ResMgr.purge (Runtime class dictionary)
- battle_modifiers_ext.battle_params.ResMgr - **DECLARES_METHOD** -> battle_modifiers_ext.battle_params.ResMgr.addToCache (Runtime class dictionary)
- battle_modifiers_ext.battle_params.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- battle_modifiers_ext.battle_params.BaseClientParamData - **INHERITS** -> battle_modifiers_ext.battle_modifier.modifier_helpers.Serializable (Runtime class __bases__)
- battle_modifiers_ext.battle_params.Set - **INHERITS** -> __builtin__.set (Runtime class __bases__)
- battle_modifiers_ext.battle_params.Set - **INHERITS** -> typing.MutableSet (Runtime class __bases__)
- battle_modifiers_ext.battle_params.Set - **DECLARES_METHOD** -> battle_modifiers_ext.battle_params.Set._gorg (Runtime class dictionary)
- battle_modifiers_ext.battle_params.BattleParamsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.battle_params.BattleParamsCache - **DECLARES_METHOD** -> battle_modifiers_ext.battle_params.BattleParamsCache.get (Runtime class dictionary)
- battle_modifiers_ext.battle_params.BattleParamsCache - **DECLARES_METHOD** -> battle_modifiers_ext.battle_params.BattleParamsCache._BattleParamsCache__initFromConfig (Runtime class dictionary)
- battle_modifiers_ext.battle_params.Tuple - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- battle_modifiers_ext.battle_params.Tuple - **DECLARES_METHOD** -> battle_modifiers_ext.battle_params.Tuple._gorg (Runtime class dictionary)
- battle_modifiers_ext.battle_params.DataType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.battle_params.ModifierDomain - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.battle_params.FakeClientParamData - **INHERITS** -> battle_modifiers_ext.battle_params.ClientParamData (Runtime class __bases__)
- battle_modifiers_ext.battle_params.FakeClientParamData - **DECLARES_METHOD** -> battle_modifiers_ext.battle_params.FakeClientParamData.descr (Runtime class dictionary)
- battle_modifiers_ext.battle_params.FakeClientParamData - **DECLARES_METHOD** -> battle_modifiers_ext.battle_params.FakeClientParamData._readUseTypes (Runtime class dictionary)
- battle_modifiers_ext.battle_params.FakeClientParamData - **DECLARES_METHOD** -> battle_modifiers_ext.battle_params.FakeClientParamData._readResName (Runtime class dictionary)
- battle_modifiers_ext.battle_params.FakeClientParamData - **DECLARES_METHOD** -> battle_modifiers_ext.battle_params.FakeClientParamData._initFromDescr (Runtime class dictionary)
- battle_modifiers_ext.battle_params.FakeClientParamData - **DECLARES_METHOD** -> battle_modifiers_ext.battle_params.FakeClientParamData._FakeClientParamData__getUseTypes (Runtime class dictionary)
- battle_modifiers_ext.battle_params.FakeClientParamData - **DECLARES_METHOD** -> battle_modifiers_ext.battle_params.FakeClientParamData._FakeClientParamData__makeDescr (Runtime class dictionary)
- battle_modifiers_ext.battle_params.BattleParamStub - **INHERITS** -> battle_modifiers_ext.battle_params.BaseBattleParam (Runtime class __bases__)
- battle_modifiers_ext.battle_params.BattleParamStub - **DECLARES_METHOD** -> battle_modifiers_ext.battle_params.BattleParamStub._initFromConfig (Runtime class dictionary)
- battle_modifiers_ext.battle_params.UseType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.battle_params.Serializable - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.battle_params.Serializable - **DECLARES_METHOD** -> battle_modifiers_ext.battle_params.Serializable._initFromDescr (Runtime class dictionary)
- battle_modifiers_ext.battle_params.Serializable - **DECLARES_METHOD** -> battle_modifiers_ext.battle_params.Serializable.descr (Runtime class dictionary)
- battle_modifiers_ext.battle_params.Serializable - **DECLARES_METHOD** -> battle_modifiers_ext.battle_params.Serializable._initFromConfig (Runtime class dictionary)
- battle_modifiers_ext.battle_params.ClientParamData - **INHERITS** -> battle_modifiers_ext.battle_params.BaseClientParamData (Runtime class __bases__)
- battle_modifiers_ext.battle_params.ClientParamData - **DECLARES_METHOD** -> battle_modifiers_ext.battle_params.ClientParamData._readResName (Runtime class dictionary)
- battle_modifiers_ext.battle_params.ClientParamData - **DECLARES_METHOD** -> battle_modifiers_ext.battle_params.ClientParamData._readUseTypes (Runtime class dictionary)
- battle_modifiers_ext.battle_params.ClientParamData - **DECLARES_METHOD** -> battle_modifiers_ext.battle_params.ClientParamData._initFromConfig (Runtime class dictionary)
- battle_modifiers_ext.battle_params.ClientParamData - **DECLARES_METHOD** -> battle_modifiers_ext.battle_params.ClientParamData._ClientParamData__readPhysicalType (Runtime class dictionary)
- battle_modifiers_ext.battle_params.ClientParamData - **DECLARES_METHOD** -> battle_modifiers_ext.battle_params.ClientParamData._ClientParamData__readDomain (Runtime class dictionary)
- battle_modifiers_ext.battle_params.DefaultClientParamData - **INHERITS** -> battle_modifiers_ext.battle_params.BaseClientParamData (Runtime class __bases__)
- battle_modifiers_ext.battle_params.DefaultClientParamData - **DECLARES_METHOD** -> battle_modifiers_ext.battle_params.DefaultClientParamData._initFromConfig (Runtime class dictionary)
- battle_modifiers_ext.battle_params.DefaultClientParamData - **DECLARES_METHOD** -> battle_modifiers_ext.battle_params.DefaultClientParamData._initFromDescr (Runtime class dictionary)