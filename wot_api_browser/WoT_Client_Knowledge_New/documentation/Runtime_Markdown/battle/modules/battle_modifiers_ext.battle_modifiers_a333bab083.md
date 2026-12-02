# battle_modifiers_ext.battle_modifiers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/battle_modifiers_ext.battle_modifiers
- **Objects:** 211
- **Updated:** 2026-12-02 10:57:30

## Objects

### battle_modifiers_ext.battle_modifiers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 55, 
  "attribute_names": [
    "Any", 
    "BATTLE_MODIFIERS_DIR", 
    "BATTLE_MODIFIERS_XML", 
    "BaseBattleParam", 
    "BattleModifier", 
    "BattleModifiers", 
    "BattleParam", 
    "BattleParams", 
    "DataSection", 
    "FAKE_PARAM_NAME", 
    "FakeBattleModifier", 
    "FakeBattleParam", 
    "GameplayImpact", 
    "IS_DEVELOPMENT", 
    "LOG_DEBUG_DEV", 
    "LOG_WARNING", 
    "List", 
    "ModificationTree", 
    "ModifierBase", 
    "ModifierDomain", 
    "ModifierRestriction", 
    "ModifierScope", 
    "NodeType", 
    "Optional", 
    "OrderedDict", 
    "ResMgr", 
    "Serializable", 
    "SoftException", 
    "TYPE_CHECKING", 
    "Tuple", 
    "Union", 
    "UseType", 
    "VSEBattleModifier", 
    "_readModifiersSection", 
    "absolute_import", 
    "battle_modifiers", 
    "battle_params", 
    "constants_modifications", 
    "g_cache", 
    "getDevGlobalModifiers", 
    "iteritems", 
    "itervalues", 
    "lfilter", 
    "listvalues", 
    "modifier_appliers", 
    "modifier_readers", 
    "readGlobalBattleModifiers", 
    "vehicle_modifications", 
    "viewvalues"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.Any

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.BATTLE_MODIFIERS_DIR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

scripts/server_xml/battle_modifiers/

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.BATTLE_MODIFIERS_XML

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

battle_modifiers.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.BaseBattleParam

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

### battle_modifiers_ext.battle_modifiers.BaseBattleParam.isHashable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.BaseBattleParam"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.BattleModifier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_BattleModifier__modificationTree", 
    "_configureParam", 
    "_initFromConfig", 
    "_initFromDescr", 
    "_makeDescr", 
    "_makeId", 
    "hasUniqueID"
  ], 
  "bases": [
    "battle_modifiers_ext.battle_modifiers.ModifierBase"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.BattleModifier._configureParam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, config)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.BattleModifier"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battle_modifiers_ext.battle_modifiers.BattleModifier._initFromConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, config, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.BattleModifier"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battle_modifiers_ext.battle_modifiers.BattleModifier._initFromDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.BattleModifier"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.BattleModifier._makeDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.BattleModifier"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.BattleModifier._makeId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.BattleModifier"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.BattleModifier.hasUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.BattleModifier"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.BattleModifiers

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "_BattleModifiers__domain", 
    "_BattleModifiers__id", 
    "_BattleModifiers__makeId", 
    "_BattleModifiers__modifiers", 
    "_BattleModifiers__scope", 
    "_initFromConfig", 
    "_initFromDescr", 
    "clearConstantsModifications", 
    "clearVehicleModifications", 
    "descr", 
    "domain", 
    "get", 
    "getConstantsModification", 
    "getConstantsOriginal", 
    "getVehicleModification", 
    "getVsePlansByAspect", 
    "haveDomain", 
    "haveScope", 
    "id", 
    "retrieveDescr", 
    "scope"
  ], 
  "bases": [
    "battle_modifiers_ext.battle_modifier.modifier_helpers.Serializable", 
    "battle_modifiers_common.battle_modifiers.BattleModifiers"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.BattleModifiers._BattleModifiers__makeId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.BattleModifiers._initFromConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, config, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battle_modifiers_ext.battle_modifiers.BattleModifiers._initFromDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.BattleModifiers.clearConstantsModifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.BattleModifiers.clearVehicleModifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battle_modifiers_ext.battle_modifiers.BattleModifiers.descr

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.BattleModifiers.domain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.BattleModifiers.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, paramId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.BattleModifiers.getConstantsModification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.BattleModifiers.getConstantsOriginal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.BattleModifiers.getVehicleModification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battle_modifiers_ext.battle_modifiers.BattleModifiers.getVsePlansByAspect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, aspect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.BattleModifiers.haveDomain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, domain)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.BattleModifiers.haveScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.BattleModifiers.id

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.BattleModifiers.retrieveDescr

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.BattleModifiers.scope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.BattleParam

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

### battle_modifiers_ext.battle_modifiers.BattleParam._initFromConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, config, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.BattleParam"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battle_modifiers_ext.battle_modifiers.BattleParam.isHashable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.BattleParam"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.BattleParam.readClientData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (config)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.BattleParam"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.BattleParam.readDataType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (config)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.BattleParam"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.BattleParam.readDomain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (config)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.BattleParam"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.BattleParam.readId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (config)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.BattleParam"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.BattleParam.readScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (config)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.BattleParam"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.BattleParams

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

### battle_modifiers_ext.battle_modifiers.DataSection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 80, 
  "attribute_names": [
    "asBinary", 
    "asBlob", 
    "asBool", 
    "asFloat", 
    "asInt", 
    "asInt64", 
    "asMatrix", 
    "asString", 
    "asVector2", 
    "asVector3", 
    "asVector4", 
    "asWideString", 
    "child", 
    "childName", 
    "cleanName", 
    "copy", 
    "copyToZip", 
    "createSection", 
    "createSectionFromString", 
    "deleteSection", 
    "getFirstIndex", 
    "has_key", 
    "insertSection", 
    "isAttribute", 
    "isNameClean", 
    "items", 
    "keys", 
    "name", 
    "parentSection", 
    "readBlob", 
    "readBool", 
    "readFloat", 
    "readFloats", 
    "readInt", 
    "readInt64", 
    "readInts", 
    "readMatrix", 
    "readString", 
    "readStrings", 
    "readVector2", 
    "readVector2s", 
    "readVector3", 
    "readVector3s", 
    "readVector4", 
    "readVector4s", 
    "readWideString", 
    "readWideStrings", 
    "references", 
    "rootSection", 
    "save", 
    "values", 
    "write", 
    "writeBlob", 
    "writeBool", 
    "writeFloat", 
    "writeFloats", 
    "writeInt", 
    "writeInt64", 
    "writeInts", 
    "writeMatrix", 
    "writeString", 
    "writeStrings", 
    "writeVector2", 
    "writeVector2s", 
    "writeVector3", 
    "writeVector3s", 
    "writeVector4", 
    "writeWideString", 
    "writeWideStrings", 
    "writewriteVector4sBlob"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### battle_modifiers_ext.battle_modifiers.DataSection.asBinary

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### battle_modifiers_ext.battle_modifiers.DataSection.asBlob

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### battle_modifiers_ext.battle_modifiers.DataSection.asBool

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### battle_modifiers_ext.battle_modifiers.DataSection.asFloat

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### battle_modifiers_ext.battle_modifiers.DataSection.asInt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### battle_modifiers_ext.battle_modifiers.DataSection.asInt64

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### battle_modifiers_ext.battle_modifiers.DataSection.asMatrix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### battle_modifiers_ext.battle_modifiers.DataSection.asString

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### battle_modifiers_ext.battle_modifiers.DataSection.asVector2

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### battle_modifiers_ext.battle_modifiers.DataSection.asVector3

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### battle_modifiers_ext.battle_modifiers.DataSection.asVector4

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### battle_modifiers_ext.battle_modifiers.DataSection.asWideString

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### battle_modifiers_ext.battle_modifiers.DataSection.child

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

child(self: ResMgr.DataSection, arg0: int) -> object

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, XML and Game Configuration

### battle_modifiers_ext.battle_modifiers.DataSection.childName

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

childName(self: ResMgr.DataSection, arg0: int) -> unicode

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Localization and Text, XML and Game Configuration

### battle_modifiers_ext.battle_modifiers.DataSection.cleanName

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

cleanName(self: ResMgr.DataSection) -> int

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, XML and Game Configuration

### battle_modifiers_ext.battle_modifiers.DataSection.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

copy(self: ResMgr.DataSection, arg0: ResMgr.DataSection) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, XML and Game Configuration

### battle_modifiers_ext.battle_modifiers.DataSection.copyToZip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

copyToZip(self: ResMgr.DataSection) -> tuple

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, XML and Game Configuration

### battle_modifiers_ext.battle_modifiers.DataSection.createSection

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

createSection(self: ResMgr.DataSection, arg0: unicode) -> object

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Localization and Text, XML and Game Configuration

### battle_modifiers_ext.battle_modifiers.DataSection.createSectionFromString

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

createSectionFromString(self: ResMgr.DataSection, arg0: unicode) -> object

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Localization and Text, XML and Game Configuration

### battle_modifiers_ext.battle_modifiers.DataSection.deleteSection

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

deleteSection(self: ResMgr.DataSection, arg0: Union[unicode, ResMgr.DataSection]) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Localization and Text, XML and Game Configuration

### battle_modifiers_ext.battle_modifiers.DataSection.getFirstIndex

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getFirstIndex(self: ResMgr.DataSection, arg0: unicode) -> int

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Localization and Text, XML and Game Configuration

### battle_modifiers_ext.battle_modifiers.DataSection.has_key

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

has_key(self: ResMgr.DataSection, arg0: unicode) -> int

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Localization and Text, XML and Game Configuration

### battle_modifiers_ext.battle_modifiers.DataSection.insertSection

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

insertSection(self: ResMgr.DataSection, arg0: unicode, arg1: int) -> object

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Localization and Text, XML and Game Configuration

### battle_modifiers_ext.battle_modifiers.DataSection.isAttribute

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Resources and Configuration

### battle_modifiers_ext.battle_modifiers.DataSection.isNameClean

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

isNameClean(self: ResMgr.DataSection) -> int

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, XML and Game Configuration

### battle_modifiers_ext.battle_modifiers.DataSection.items

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

items(self: ResMgr.DataSection) -> list

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, XML and Game Configuration

### battle_modifiers_ext.battle_modifiers.DataSection.keys

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

keys(self: ResMgr.DataSection) -> list

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, XML and Game Configuration

### battle_modifiers_ext.battle_modifiers.DataSection.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### battle_modifiers_ext.battle_modifiers.DataSection.parentSection

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

parentSection(self: ResMgr.DataSection) -> ResMgr.DataSection

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, XML and Game Configuration

### battle_modifiers_ext.battle_modifiers.DataSection.readBlob

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readBlob(self: ResMgr.DataSection, path: unicode, default: Optional[unicode] = None) -> unicode

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, File System and Packages, Localization and Text

### battle_modifiers_ext.battle_modifiers.DataSection.readBool

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readBool(self: ResMgr.DataSection, path: unicode, default: Optional[bool] = None) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, File System and Packages, Localization and Text

### battle_modifiers_ext.battle_modifiers.DataSection.readFloat

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readFloat(self: ResMgr.DataSection, path: unicode, default: Optional[float] = None) -> float

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, File System and Packages, Localization and Text

### battle_modifiers_ext.battle_modifiers.DataSection.readFloats

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readFloats(self: ResMgr.DataSection, arg0: unicode) -> tuple

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Localization and Text, XML and Game Configuration

### battle_modifiers_ext.battle_modifiers.DataSection.readInt

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readInt(self: ResMgr.DataSection, path: unicode, default: Optional[int] = None) -> int

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, File System and Packages, Localization and Text

### battle_modifiers_ext.battle_modifiers.DataSection.readInt64

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readInt64(self: ResMgr.DataSection, path: unicode, default: Optional[int] = None) -> int

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, File System and Packages, Localization and Text

### battle_modifiers_ext.battle_modifiers.DataSection.readInts

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readInts(self: ResMgr.DataSection, arg0: unicode) -> tuple

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Localization and Text, XML and Game Configuration

### battle_modifiers_ext.battle_modifiers.DataSection.readMatrix

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readMatrix(self: ResMgr.DataSection, path: unicode, default: Optional[Matrix] = None) -> Matrix

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, File System and Packages, Localization and Text

### battle_modifiers_ext.battle_modifiers.DataSection.readString

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readString(self: ResMgr.DataSection, path: unicode, default: Optional[unicode] = None) -> str

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, File System and Packages, Localization and Text

### battle_modifiers_ext.battle_modifiers.DataSection.readStrings

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readStrings(self: ResMgr.DataSection, arg0: unicode) -> tuple

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Localization and Text, XML and Game Configuration

### battle_modifiers_ext.battle_modifiers.DataSection.readVector2

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readVector2(self: ResMgr.DataSection, path: unicode, default: Optional[Vector2] = None) -> Vector2

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, File System and Packages, Localization and Text

### battle_modifiers_ext.battle_modifiers.DataSection.readVector2s

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readVector2s(self: ResMgr.DataSection, arg0: unicode) -> tuple

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Localization and Text, XML and Game Configuration

### battle_modifiers_ext.battle_modifiers.DataSection.readVector3

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readVector3(self: ResMgr.DataSection, path: unicode, default: Optional[Vector3] = None) -> Vector3

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, File System and Packages, Localization and Text

### battle_modifiers_ext.battle_modifiers.DataSection.readVector3s

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readVector3s(self: ResMgr.DataSection, arg0: unicode) -> tuple

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Localization and Text, XML and Game Configuration

### battle_modifiers_ext.battle_modifiers.DataSection.readVector4

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readVector4(self: ResMgr.DataSection, path: unicode, default: Optional[Vector4] = None) -> Vector4

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, File System and Packages, Localization and Text

### battle_modifiers_ext.battle_modifiers.DataSection.readVector4s

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readVector4s(self: ResMgr.DataSection, arg0: unicode) -> tuple

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Localization and Text, XML and Game Configuration

### battle_modifiers_ext.battle_modifiers.DataSection.readWideString

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readWideString(self: ResMgr.DataSection, path: unicode, default: Optional[unicode] = None) -> unicode

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, File System and Packages, Localization and Text

### battle_modifiers_ext.battle_modifiers.DataSection.readWideStrings

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readWideStrings(self: ResMgr.DataSection, arg0: unicode) -> tuple

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Localization and Text, XML and Game Configuration

### battle_modifiers_ext.battle_modifiers.DataSection.references

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### battle_modifiers_ext.battle_modifiers.DataSection.rootSection

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

rootSection(self: ResMgr.DataSection) -> ResMgr.DataSection

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, XML and Game Configuration

### battle_modifiers_ext.battle_modifiers.DataSection.save

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

save(self: ResMgr.DataSection, path: unicode = u'') -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, File System and Packages, Localization and Text

### battle_modifiers_ext.battle_modifiers.DataSection.values

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

values(self: ResMgr.DataSection) -> list

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, XML and Game Configuration

### battle_modifiers_ext.battle_modifiers.DataSection.write

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

write(self: ResMgr.DataSection, arg0: unicode, arg1: Union[unicode, unicode, int, int, float, Vector2, Vector3, Vector4, Matrix, bool]) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Localization and Text, XML and Game Configuration

### battle_modifiers_ext.battle_modifiers.DataSection.writeBlob

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeBlob(self: ResMgr.DataSection, arg0: unicode, arg1: unicode) -> object

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Localization and Text, XML and Game Configuration

### battle_modifiers_ext.battle_modifiers.DataSection.writeBool

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeBool(self: ResMgr.DataSection, arg0: unicode, arg1: bool) -> object

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Localization and Text, XML and Game Configuration

### battle_modifiers_ext.battle_modifiers.DataSection.writeFloat

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeFloat(self: ResMgr.DataSection, arg0: unicode, arg1: float) -> object

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Localization and Text, XML and Game Configuration

### battle_modifiers_ext.battle_modifiers.DataSection.writeFloats

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeFloats(self: ResMgr.DataSection, arg0: unicode, arg1: List[float]) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Localization and Text, XML and Game Configuration

### battle_modifiers_ext.battle_modifiers.DataSection.writeInt

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeInt(self: ResMgr.DataSection, arg0: unicode, arg1: int) -> object

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Localization and Text, XML and Game Configuration

### battle_modifiers_ext.battle_modifiers.DataSection.writeInt64

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeInt64(self: ResMgr.DataSection, arg0: unicode, arg1: int) -> object

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Localization and Text, XML and Game Configuration

### battle_modifiers_ext.battle_modifiers.DataSection.writeInts

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeInts(self: ResMgr.DataSection, arg0: unicode, arg1: List[int]) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Localization and Text, XML and Game Configuration

### battle_modifiers_ext.battle_modifiers.DataSection.writeMatrix

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeMatrix(self: ResMgr.DataSection, arg0: unicode, arg1: Matrix) -> object

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Localization and Text, XML and Game Configuration

### battle_modifiers_ext.battle_modifiers.DataSection.writeString

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeString(self: ResMgr.DataSection, arg0: unicode, arg1: unicode) -> object

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Localization and Text, XML and Game Configuration

### battle_modifiers_ext.battle_modifiers.DataSection.writeStrings

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeStrings(self: ResMgr.DataSection, arg0: unicode, arg1: List[unicode]) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Localization and Text, XML and Game Configuration

### battle_modifiers_ext.battle_modifiers.DataSection.writeVector2

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeVector2(self: ResMgr.DataSection, arg0: unicode, arg1: Vector2) -> object

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Localization and Text, XML and Game Configuration

### battle_modifiers_ext.battle_modifiers.DataSection.writeVector2s

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeVector2s(self: ResMgr.DataSection, arg0: unicode, arg1: List[Vector2]) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Localization and Text, XML and Game Configuration

### battle_modifiers_ext.battle_modifiers.DataSection.writeVector3

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeVector3(self: ResMgr.DataSection, arg0: unicode, arg1: Vector3) -> object

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Localization and Text, XML and Game Configuration

### battle_modifiers_ext.battle_modifiers.DataSection.writeVector3s

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeVector3s(self: ResMgr.DataSection, arg0: unicode, arg1: List[Vector3]) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Localization and Text, XML and Game Configuration

### battle_modifiers_ext.battle_modifiers.DataSection.writeVector4

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeVector4(self: ResMgr.DataSection, arg0: unicode, arg1: Vector4) -> object

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Localization and Text, XML and Game Configuration

### battle_modifiers_ext.battle_modifiers.DataSection.writeWideString

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeWideString(self: ResMgr.DataSection, arg0: unicode, arg1: unicode) -> object

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Localization and Text, XML and Game Configuration

### battle_modifiers_ext.battle_modifiers.DataSection.writeWideStrings

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeWideStrings(self: ResMgr.DataSection, arg0: unicode, arg1: List[unicode]) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Localization and Text, XML and Game Configuration

### battle_modifiers_ext.battle_modifiers.DataSection.writewriteVector4sBlob

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writewriteVector4sBlob(self: ResMgr.DataSection, arg0: unicode, arg1: List[Vector4]) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Localization and Text, XML and Game Configuration

### battle_modifiers_ext.battle_modifiers.FAKE_PARAM_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

fakeParam

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.FakeBattleModifier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_FakeBattleModifier__readRestrictions", 
    "_FakeBattleModifier__readUseType", 
    "_FakeBattleModifier__readValue", 
    "_configureParam", 
    "_initFromConfig", 
    "_initFromDescr", 
    "_makeDescr", 
    "_makeId"
  ], 
  "bases": [
    "battle_modifiers_ext.battle_modifiers.ModifierBase"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.FakeBattleModifier._FakeBattleModifier__readRestrictions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, config)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.FakeBattleModifier"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.FakeBattleModifier._FakeBattleModifier__readUseType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, config)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.FakeBattleModifier"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.FakeBattleModifier._FakeBattleModifier__readValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, config)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.FakeBattleModifier"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.FakeBattleModifier._configureParam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, config)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.FakeBattleModifier"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battle_modifiers_ext.battle_modifiers.FakeBattleModifier._initFromConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, config, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.FakeBattleModifier"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battle_modifiers_ext.battle_modifiers.FakeBattleModifier._initFromDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.FakeBattleModifier"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.FakeBattleModifier._makeDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.FakeBattleModifier"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.FakeBattleModifier._makeId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.FakeBattleModifier"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.FakeBattleParam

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

### battle_modifiers_ext.battle_modifiers.FakeBattleParam._FakeBattleParam__initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, source)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.FakeBattleParam"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.FakeBattleParam._FakeBattleParam__makeDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.FakeBattleParam"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.FakeBattleParam._initFromConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, config, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.FakeBattleParam"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battle_modifiers_ext.battle_modifiers.FakeBattleParam._initFromDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.FakeBattleParam"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.FakeBattleParam.descr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.FakeBattleParam"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.GameplayImpact

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ALL", 
    "HIDDEN", 
    "ID_TO_NAME", 
    "NAMES", 
    "NAME_TO_ID", 
    "NEGATIVE", 
    "POSITIVE", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.IS_DEVELOPMENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.LOG_DEBUG_DEV

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### battle_modifiers_ext.battle_modifiers.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### battle_modifiers_ext.battle_modifiers.List

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.List._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.List"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.ModificationTree

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "_ModificationTree__descr", 
    "_ModificationTree__id", 
    "_ModificationTree__makeId", 
    "_ModificationTree__parseRootNode", 
    "_ModificationTree__parseShellNode", 
    "_ModificationTree__parseVehicleNode", 
    "_ModificationTree__readModificationNode", 
    "_ModificationTree__readNodes", 
    "_ModificationTree__readRootNode", 
    "_ModificationTree__readShellFilterKeys", 
    "_ModificationTree__readShellNode", 
    "_ModificationTree__readVehicleFilterKeys", 
    "_ModificationTree__readVehicleNode", 
    "_ModificationTree__retrieveModificationNode", 
    "_initFromConfig", 
    "_initFromDescr", 
    "descr", 
    "id", 
    "nodes", 
    "param"
  ], 
  "bases": [
    "battle_modifiers_ext.battle_modifier.modifier_helpers.Serializable"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.ModificationTree._ModificationTree__makeId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.ModificationTree"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.ModificationTree._ModificationTree__parseRootNode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr, accDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.ModificationTree"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### battle_modifiers_ext.battle_modifiers.ModificationTree._ModificationTree__parseShellNode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr, accDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.ModificationTree"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, XML and Game Configuration

### battle_modifiers_ext.battle_modifiers.ModificationTree._ModificationTree__parseVehicleNode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr, accDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.ModificationTree"
}

**Additional Topics:** Equipment and Consumables, Vehicles, XML and Game Configuration

### battle_modifiers_ext.battle_modifiers.ModificationTree._ModificationTree__readModificationNode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, config)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.ModificationTree"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### battle_modifiers_ext.battle_modifiers.ModificationTree._ModificationTree__readNodes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, config, nodeType, accDict, accDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.ModificationTree"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### battle_modifiers_ext.battle_modifiers.ModificationTree._ModificationTree__readRootNode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, config, accDict, accDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.ModificationTree"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### battle_modifiers_ext.battle_modifiers.ModificationTree._ModificationTree__readShellFilterKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, config, isImproved)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.ModificationTree"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.ModificationTree._ModificationTree__readShellNode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, config, accDict, accDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.ModificationTree"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, XML and Game Configuration

### battle_modifiers_ext.battle_modifiers.ModificationTree._ModificationTree__readVehicleFilterKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, config)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.ModificationTree"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battle_modifiers_ext.battle_modifiers.ModificationTree._ModificationTree__readVehicleNode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, config, accDict, accDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.ModificationTree"
}

**Additional Topics:** Equipment and Consumables, Vehicles, XML and Game Configuration

### battle_modifiers_ext.battle_modifiers.ModificationTree._ModificationTree__retrieveModificationNode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.ModificationTree"
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### battle_modifiers_ext.battle_modifiers.ModificationTree._initFromConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, config, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.ModificationTree"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battle_modifiers_ext.battle_modifiers.ModificationTree._initFromDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.ModificationTree"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.ModificationTree.descr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.ModificationTree"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.ModificationTree.id

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.ModificationTree"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.ModifierBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_configureGameplayImpact", 
    "_configureParam", 
    "_descr", 
    "_id", 
    "_initFromConfig", 
    "_makeDescr", 
    "_makeId", 
    "descr", 
    "gameplayImpact", 
    "hasUniqueID", 
    "id", 
    "maxValue", 
    "minValue", 
    "param", 
    "useType", 
    "value"
  ], 
  "bases": [
    "battle_modifiers_ext.battle_modifier.modifier_helpers.Serializable"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.ModifierBase._configureGameplayImpact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, config)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.ModifierBase"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battle_modifiers_ext.battle_modifiers.ModifierBase._configureParam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, config)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.ModifierBase"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battle_modifiers_ext.battle_modifiers.ModifierBase._initFromConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, config, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.ModifierBase"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battle_modifiers_ext.battle_modifiers.ModifierBase._makeDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.ModifierBase"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.ModifierBase._makeId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.ModifierBase"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.ModifierBase.descr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.ModifierBase"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.ModifierBase.hasUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.ModifierBase"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.ModifierBase.id

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.ModifierBase"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.ModifierDomain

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

### battle_modifiers_ext.battle_modifiers.ModifierRestriction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ALL", 
    "ID_TO_NAME", 
    "LIMITS", 
    "MAX", 
    "MIN", 
    "NAMES", 
    "NAME_TO_ID", 
    "USE_TYPES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.ModifierScope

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

### battle_modifiers_ext.battle_modifiers.NodeType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ROOT", 
    "SHELL", 
    "SUPPORTED_DOMAINS", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, XML and Game Configuration

### battle_modifiers_ext.battle_modifiers.Optional

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.OrderedDict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "copy", 
    "fromkeys", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "move_to_end", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict", 
    "_abcoll.MutableMapping"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.OrderedDict.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.OrderedDict"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.OrderedDict.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.OrderedDict"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.OrderedDict.fromkeys

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.OrderedDict"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.OrderedDict.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.OrderedDict"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.OrderedDict.iteritems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.OrderedDict"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.OrderedDict.iterkeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.OrderedDict"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.OrderedDict.itervalues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.OrderedDict"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.OrderedDict.keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.OrderedDict"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.OrderedDict.move_to_end

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.OrderedDict"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.OrderedDict.pop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.OrderedDict"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.OrderedDict.popitem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.OrderedDict"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.OrderedDict.setdefault

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.OrderedDict"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.OrderedDict.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.OrderedDict"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.OrderedDict.values

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.OrderedDict"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.ResMgr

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

### battle_modifiers_ext.battle_modifiers.ResMgr.addToCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ftPath, xml)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.ResMgr"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battle_modifiers_ext.battle_modifiers.ResMgr.findFirstPathOccurrence

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.ResMgr"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Resources and Configuration

### battle_modifiers_ext.battle_modifiers.ResMgr.isInCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (filePath)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.ResMgr"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battle_modifiers_ext.battle_modifiers.ResMgr.openSection

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.ResMgr"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, File System and Packages, XML and Game Configuration

### battle_modifiers_ext.battle_modifiers.ResMgr.purge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.ResMgr"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battle_modifiers_ext.battle_modifiers.Serializable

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

### battle_modifiers_ext.battle_modifiers.Serializable._initFromConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, source, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.Serializable"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battle_modifiers_ext.battle_modifiers.Serializable._initFromDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.Serializable"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.Serializable.descr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.Serializable"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.SoftException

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

### battle_modifiers_ext.battle_modifiers.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.Tuple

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

### battle_modifiers_ext.battle_modifiers.Tuple._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.Tuple"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.Union

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.UseType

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

### battle_modifiers_ext.battle_modifiers.VSEBattleModifier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_configureGameplayImpact", 
    "_configureParam", 
    "_initFromConfig", 
    "_initFromDescr", 
    "_makeDescr", 
    "_makeId"
  ], 
  "bases": [
    "battle_modifiers_ext.battle_modifiers.ModifierBase"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.VSEBattleModifier._configureGameplayImpact

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.VSEBattleModifier"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battle_modifiers_ext.battle_modifiers.VSEBattleModifier._configureParam

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.VSEBattleModifier"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battle_modifiers_ext.battle_modifiers.VSEBattleModifier._initFromConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, config, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.VSEBattleModifier"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### battle_modifiers_ext.battle_modifiers.VSEBattleModifier._initFromDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, descr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.VSEBattleModifier"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.VSEBattleModifier._makeDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.VSEBattleModifier"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.VSEBattleModifier._makeId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifiers.VSEBattleModifier"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers._readModifiersSection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (battleModifiersXML=battle_modifiers.xml)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### battle_modifiers_ext.battle_modifiers.g_cache

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.getDevGlobalModifiers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.iteritems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.itervalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.lfilter

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

filter(function or None, iterable) -> list, string or tuple

Return a sequence yielding those items of iterable for which function(item)
is true. If function is None, return the items that are true.
If iterable is a string or a tuple, the result also has that type; otherwise
it is always a list.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.listvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.readGlobalBattleModifiers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (battleModifiersXML=battle_modifiers.xml)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifiers.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- battle_modifiers_ext.battle_modifiers.ModificationTree - **INHERITS** -> battle_modifiers_ext.battle_modifier.modifier_helpers.Serializable (Runtime class __bases__)
- battle_modifiers_ext.battle_modifiers.ModificationTree - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.ModificationTree._ModificationTree__readRootNode (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.ModificationTree - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.ModificationTree._ModificationTree__retrieveModificationNode (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.ModificationTree - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.ModificationTree._ModificationTree__readShellFilterKeys (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.ModificationTree - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.ModificationTree._ModificationTree__parseVehicleNode (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.ModificationTree - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.ModificationTree._ModificationTree__makeId (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.ModificationTree - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.ModificationTree._ModificationTree__parseRootNode (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.ModificationTree - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.ModificationTree.id (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.ModificationTree - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.ModificationTree._ModificationTree__readModificationNode (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.ModificationTree - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.ModificationTree.descr (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.ModificationTree - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.ModificationTree._ModificationTree__readNodes (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.ModificationTree - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.ModificationTree._ModificationTree__readShellNode (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.ModificationTree - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.ModificationTree._ModificationTree__readVehicleFilterKeys (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.ModificationTree - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.ModificationTree._initFromDescr (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.ModificationTree - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.ModificationTree._ModificationTree__parseShellNode (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.ModificationTree - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.ModificationTree._initFromConfig (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.ModificationTree - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.ModificationTree._ModificationTree__readVehicleNode (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.GameplayImpact - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.battle_modifiers.ResMgr - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.battle_modifiers.ResMgr - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.ResMgr.isInCache (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.ResMgr - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.ResMgr.findFirstPathOccurrence (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.ResMgr - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.ResMgr.openSection (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.ResMgr - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.ResMgr.purge (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.ResMgr - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.ResMgr.addToCache (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.OrderedDict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- battle_modifiers_ext.battle_modifiers.OrderedDict - **INHERITS** -> _abcoll.MutableMapping (Runtime class __bases__)
- battle_modifiers_ext.battle_modifiers.OrderedDict - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.OrderedDict.keys (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.OrderedDict - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.OrderedDict.iteritems (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.OrderedDict - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.OrderedDict.update (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.OrderedDict - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.OrderedDict.pop (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.OrderedDict - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.OrderedDict.move_to_end (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.OrderedDict - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.OrderedDict.popitem (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.OrderedDict - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.OrderedDict.copy (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.OrderedDict - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.OrderedDict.iterkeys (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.OrderedDict - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.OrderedDict.fromkeys (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.OrderedDict - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.OrderedDict.setdefault (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.OrderedDict - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.OrderedDict.items (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.OrderedDict - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.OrderedDict.clear (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.OrderedDict - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.OrderedDict.values (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.OrderedDict - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.OrderedDict.itervalues (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.VSEBattleModifier - **INHERITS** -> battle_modifiers_ext.battle_modifiers.ModifierBase (Runtime class __bases__)
- battle_modifiers_ext.battle_modifiers.VSEBattleModifier - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.VSEBattleModifier._makeId (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.VSEBattleModifier - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.VSEBattleModifier._makeDescr (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.VSEBattleModifier - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.VSEBattleModifier._initFromDescr (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.VSEBattleModifier - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.VSEBattleModifier._configureGameplayImpact (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.VSEBattleModifier - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.VSEBattleModifier._initFromConfig (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.VSEBattleModifier - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.VSEBattleModifier._configureParam (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers - **IMPORTS** -> battle_modifiers_ext.battle_modifier.modifier_readers (Runtime module namespace reference)
- battle_modifiers_ext.battle_modifiers.BattleParam - **INHERITS** -> battle_modifiers_ext.battle_params.BaseBattleParam (Runtime class __bases__)
- battle_modifiers_ext.battle_modifiers.BattleParam - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.BattleParam.readDataType (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.BattleParam - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.BattleParam.readId (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.BattleParam - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.BattleParam.isHashable (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.BattleParam - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.BattleParam.readClientData (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.BattleParam - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.BattleParam._initFromConfig (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.BattleParam - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.BattleParam.readScope (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.BattleParam - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.BattleParam.readDomain (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers - **IMPORTS** -> battle_modifiers_common.battle_modifiers (Runtime module namespace reference)
- battle_modifiers_ext.battle_modifiers.Tuple - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- battle_modifiers_ext.battle_modifiers.Tuple - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.Tuple._gorg (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- battle_modifiers_ext.battle_modifiers.DataSection - **DECLARES_PROPERTY** -> battle_modifiers_ext.battle_modifiers.DataSection.asMatrix (Runtime property descriptor)
- battle_modifiers_ext.battle_modifiers.DataSection - **DECLARES_PROPERTY** -> battle_modifiers_ext.battle_modifiers.DataSection.asBlob (Runtime property descriptor)
- battle_modifiers_ext.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.DataSection.writeVector2s (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.DataSection.writeString (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.DataSection.copyToZip (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.DataSection.writeWideStrings (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.DataSection.readVector3 (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.DataSection.writeInt64 (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.DataSection.childName (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.DataSection.getFirstIndex (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.DataSection.has_key (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.DataSection.readWideString (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection - **DECLARES_PROPERTY** -> battle_modifiers_ext.battle_modifiers.DataSection.asString (Runtime property descriptor)
- battle_modifiers_ext.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.DataSection.readMatrix (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.DataSection.write (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection - **DECLARES_PROPERTY** -> battle_modifiers_ext.battle_modifiers.DataSection.asVector4 (Runtime property descriptor)
- battle_modifiers_ext.battle_modifiers.DataSection - **DECLARES_PROPERTY** -> battle_modifiers_ext.battle_modifiers.DataSection.asFloat (Runtime property descriptor)
- battle_modifiers_ext.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.DataSection.readVector4s (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.DataSection.readFloat (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.DataSection.readInt64 (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.DataSection.writeMatrix (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.DataSection.cleanName (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.DataSection.writeBool (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.DataSection.readInt (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.DataSection.readWideStrings (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.DataSection.writeVector3 (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection - **DECLARES_PROPERTY** -> battle_modifiers_ext.battle_modifiers.DataSection.asVector2 (Runtime property descriptor)
- battle_modifiers_ext.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.DataSection.readBlob (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.DataSection.writeFloats (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.DataSection.writeVector4 (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.DataSection.readBool (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.DataSection.readFloats (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.DataSection.createSection (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.DataSection.readStrings (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection - **DECLARES_PROPERTY** -> battle_modifiers_ext.battle_modifiers.DataSection.asVector3 (Runtime property descriptor)
- battle_modifiers_ext.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.DataSection.parentSection (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection - **DECLARES_PROPERTY** -> battle_modifiers_ext.battle_modifiers.DataSection.asWideString (Runtime property descriptor)
- battle_modifiers_ext.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.DataSection.writeVector3s (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection - **DECLARES_PROPERTY** -> battle_modifiers_ext.battle_modifiers.DataSection.name (Runtime property descriptor)
- battle_modifiers_ext.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.DataSection.keys (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.DataSection.readVector4 (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.DataSection.readVector2 (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection - **DECLARES_PROPERTY** -> battle_modifiers_ext.battle_modifiers.DataSection.isAttribute (Runtime property descriptor)
- battle_modifiers_ext.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.DataSection.writeStrings (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.DataSection.readInts (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.DataSection.insertSection (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.DataSection.createSectionFromString (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.DataSection.copy (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.DataSection.readString (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection - **DECLARES_PROPERTY** -> battle_modifiers_ext.battle_modifiers.DataSection.asBinary (Runtime property descriptor)
- battle_modifiers_ext.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.DataSection.child (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.DataSection.save (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection - **DECLARES_PROPERTY** -> battle_modifiers_ext.battle_modifiers.DataSection.asBool (Runtime property descriptor)
- battle_modifiers_ext.battle_modifiers.DataSection - **DECLARES_PROPERTY** -> battle_modifiers_ext.battle_modifiers.DataSection.asInt64 (Runtime property descriptor)
- battle_modifiers_ext.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.DataSection.deleteSection (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.DataSection.items (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.DataSection.isNameClean (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.DataSection.writeWideString (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.DataSection.rootSection (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.DataSection.writeBlob (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.DataSection.writeVector2 (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.DataSection.writewriteVector4sBlob (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.DataSection.values (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.DataSection.writeFloat (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.DataSection.writeInt (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection - **DECLARES_PROPERTY** -> battle_modifiers_ext.battle_modifiers.DataSection.references (Runtime property descriptor)
- battle_modifiers_ext.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.DataSection.readVector3s (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.DataSection.writeInts (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.DataSection - **DECLARES_PROPERTY** -> battle_modifiers_ext.battle_modifiers.DataSection.asInt (Runtime property descriptor)
- battle_modifiers_ext.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.DataSection.readVector2s (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers - **IMPORTS** -> battle_modifiers_ext.modification_cache.constants_modifications (Runtime module namespace reference)
- battle_modifiers_ext.battle_modifiers.ModifierBase - **INHERITS** -> battle_modifiers_ext.battle_modifier.modifier_helpers.Serializable (Runtime class __bases__)
- battle_modifiers_ext.battle_modifiers.ModifierBase - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.ModifierBase.descr (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.ModifierBase - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.ModifierBase._makeId (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.ModifierBase - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.ModifierBase._makeDescr (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.ModifierBase - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.ModifierBase.hasUniqueID (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.ModifierBase - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.ModifierBase._configureGameplayImpact (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.ModifierBase - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.ModifierBase._initFromConfig (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.ModifierBase - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.ModifierBase.id (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.ModifierBase - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.ModifierBase._configureParam (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers - **IMPORTS** -> battle_modifiers_ext.battle_params (Runtime module namespace reference)
- battle_modifiers_ext.battle_modifiers.BattleParams - **INHERITS** -> future.types.newobject.newobject (Runtime class __bases__)
- battle_modifiers_ext.battle_modifiers.FakeBattleParam - **INHERITS** -> battle_modifiers_ext.battle_params.BaseBattleParam (Runtime class __bases__)
- battle_modifiers_ext.battle_modifiers.FakeBattleParam - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.FakeBattleParam.descr (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.FakeBattleParam - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.FakeBattleParam._initFromDescr (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.FakeBattleParam - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.FakeBattleParam._FakeBattleParam__makeDescr (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.FakeBattleParam - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.FakeBattleParam._FakeBattleParam__initialize (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.FakeBattleParam - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.FakeBattleParam._initFromConfig (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.BattleModifier - **INHERITS** -> battle_modifiers_ext.battle_modifiers.ModifierBase (Runtime class __bases__)
- battle_modifiers_ext.battle_modifiers.BattleModifier - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.BattleModifier._makeId (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.BattleModifier - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.BattleModifier._makeDescr (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.BattleModifier - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.BattleModifier.hasUniqueID (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.BattleModifier - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.BattleModifier._initFromDescr (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.BattleModifier - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.BattleModifier._initFromConfig (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.BattleModifier - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.BattleModifier._configureParam (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.List - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- battle_modifiers_ext.battle_modifiers.List - **INHERITS** -> typing.MutableSequence (Runtime class __bases__)
- battle_modifiers_ext.battle_modifiers.List - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.List._gorg (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.BaseBattleParam - **INHERITS** -> battle_modifiers_ext.battle_modifier.modifier_helpers.Serializable (Runtime class __bases__)
- battle_modifiers_ext.battle_modifiers.BaseBattleParam - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.BaseBattleParam.isHashable (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- battle_modifiers_ext.battle_modifiers.ModifierScope - **INHERITS** -> future.types.newobject.newobject (Runtime class __bases__)
- battle_modifiers_ext.battle_modifiers - **IMPORTS** -> battle_modifiers_ext.modification_cache.vehicle_modifications (Runtime module namespace reference)
- battle_modifiers_ext.battle_modifiers.NodeType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.battle_modifiers.ModifierDomain - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.battle_modifiers.UseType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.battle_modifiers.Serializable - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.battle_modifiers.Serializable - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.Serializable._initFromDescr (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.Serializable - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.Serializable.descr (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.Serializable - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.Serializable._initFromConfig (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.ModifierRestriction - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.battle_modifiers.BattleModifiers - **INHERITS** -> battle_modifiers_ext.battle_modifier.modifier_helpers.Serializable (Runtime class __bases__)
- battle_modifiers_ext.battle_modifiers.BattleModifiers - **INHERITS** -> battle_modifiers_common.battle_modifiers.BattleModifiers (Runtime class __bases__)
- battle_modifiers_ext.battle_modifiers.BattleModifiers - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.BattleModifiers.get (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.BattleModifiers - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.BattleModifiers.domain (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.BattleModifiers - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.BattleModifiers._initFromConfig (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.BattleModifiers - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.BattleModifiers.getConstantsModification (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.BattleModifiers - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.BattleModifiers.getVehicleModification (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.BattleModifiers - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.BattleModifiers.getVsePlansByAspect (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.BattleModifiers - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.BattleModifiers.retrieveDescr (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.BattleModifiers - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.BattleModifiers.id (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.BattleModifiers - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.BattleModifiers.haveScope (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.BattleModifiers - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.BattleModifiers._BattleModifiers__makeId (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.BattleModifiers - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.BattleModifiers.descr (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.BattleModifiers - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.BattleModifiers._initFromDescr (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.BattleModifiers - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.BattleModifiers.clearVehicleModifications (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.BattleModifiers - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.BattleModifiers.haveDomain (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.BattleModifiers - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.BattleModifiers.getConstantsOriginal (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.BattleModifiers - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.BattleModifiers.scope (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.BattleModifiers - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.BattleModifiers.clearConstantsModifications (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.FakeBattleModifier - **INHERITS** -> battle_modifiers_ext.battle_modifiers.ModifierBase (Runtime class __bases__)
- battle_modifiers_ext.battle_modifiers.FakeBattleModifier - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.FakeBattleModifier._makeId (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.FakeBattleModifier - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.FakeBattleModifier._makeDescr (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.FakeBattleModifier - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.FakeBattleModifier._initFromDescr (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.FakeBattleModifier - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.FakeBattleModifier._initFromConfig (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.FakeBattleModifier - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.FakeBattleModifier._FakeBattleModifier__readRestrictions (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.FakeBattleModifier - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.FakeBattleModifier._FakeBattleModifier__readUseType (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.FakeBattleModifier - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.FakeBattleModifier._FakeBattleModifier__readValue (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers.FakeBattleModifier - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifiers.FakeBattleModifier._configureParam (Runtime class dictionary)
- battle_modifiers_ext.battle_modifiers - **IMPORTS** -> battle_modifiers_ext.battle_modifier.modifier_appliers (Runtime module namespace reference)