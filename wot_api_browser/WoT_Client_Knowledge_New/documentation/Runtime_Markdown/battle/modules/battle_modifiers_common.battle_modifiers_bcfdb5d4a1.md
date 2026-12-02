# battle_modifiers_common.battle_modifiers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/battle_modifiers_common.battle_modifiers
- **Objects:** 115
- **Updated:** 2026-12-02 10:57:29

## Objects

### battle_modifiers_common.battle_modifiers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/battle_modifiers_common/battle_modifiers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "AOI", 
    "Any", 
    "BATTLE_MODIFIERS_TYPE", 
    "BattleModifiers", 
    "BattleParams", 
    "CONSTANTS_ORIGINAL", 
    "ConstantsSet", 
    "DAMAGE_INTERPOLATION_DIST_FIRST", 
    "DAMAGE_INTERPOLATION_DIST_LAST", 
    "DataSection", 
    "Dict", 
    "EXT_DATA_MODIFIERS_KEY", 
    "List", 
    "ModifierScope", 
    "ModifiersContext", 
    "Optional", 
    "PIERCING_POWER_INTERPOLATION_DIST_FIRST", 
    "PIERCING_POWER_INTERPOLATION_DIST_LAST", 
    "TYPE_CHECKING", 
    "Tuple", 
    "Union", 
    "absolute_import", 
    "getDevGlobalModifiers", 
    "object", 
    "viewitems", 
    "viewvalues"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_common.battle_modifiers.AOI

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "CIRCULAR_AOI_MARGIN", 
    "ENABLE_MANUAL_RULES", 
    "UPDATE_INTERVAL", 
    "VEHICLE_CIRCULAR_AOI_RADIUS", 
    "VEHICLE_CIRCULAR_AOI_RADIUS_HYSTERESIS_MARGIN"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_common.battle_modifiers.Any

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_common.battle_modifiers.BATTLE_MODIFIERS_TYPE

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_common.battle_modifiers.BattleModifiers

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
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
    "future.types.newobject.newobject"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_common.battle_modifiers.BattleModifiers.clearConstantsModifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_common.battle_modifiers.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_common.battle_modifiers.BattleModifiers.clearVehicleModifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_common.battle_modifiers.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battle_modifiers_common.battle_modifiers.BattleModifiers.descr

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_common.battle_modifiers.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_common.battle_modifiers.BattleModifiers.domain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_common.battle_modifiers.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_common.battle_modifiers.BattleModifiers.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, paramId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_common.battle_modifiers.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_common.battle_modifiers.BattleModifiers.getConstantsModification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_common.battle_modifiers.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_common.battle_modifiers.BattleModifiers.getConstantsOriginal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_common.battle_modifiers.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_common.battle_modifiers.BattleModifiers.getVehicleModification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_common.battle_modifiers.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battle_modifiers_common.battle_modifiers.BattleModifiers.getVsePlansByAspect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, aspect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_common.battle_modifiers.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_common.battle_modifiers.BattleModifiers.haveDomain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, domain)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_common.battle_modifiers.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_common.battle_modifiers.BattleModifiers.haveScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_common.battle_modifiers.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_common.battle_modifiers.BattleModifiers.id

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_common.battle_modifiers.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_common.battle_modifiers.BattleModifiers.retrieveDescr

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_common.battle_modifiers.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_common.battle_modifiers.BattleModifiers.scope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_common.battle_modifiers.BattleModifiers"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_common.battle_modifiers.BattleParams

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

### battle_modifiers_common.battle_modifiers.ConstantsSet

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "DAMAGE_INTERPOLATION_DIST_FIRST", 
    "DAMAGE_INTERPOLATION_DIST_LAST", 
    "PIERCING_POWER_INTERPOLATION_DIST_FIRST", 
    "PIERCING_POWER_INTERPOLATION_DIST_LAST", 
    "VEHICLE_CIRCULAR_AOI_RADIUS", 
    "VEHICLE_CIRCULAR_AOI_RADIUS_HYSTERESIS_MARGIN"
  ], 
  "bases": [
    "future.types.newobject.newobject"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_common.battle_modifiers.DAMAGE_INTERPOLATION_DIST_FIRST

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

50.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### battle_modifiers_common.battle_modifiers.DAMAGE_INTERPOLATION_DIST_LAST

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

500.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### battle_modifiers_common.battle_modifiers.DataSection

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

### battle_modifiers_common.battle_modifiers.DataSection.asBinary

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### battle_modifiers_common.battle_modifiers.DataSection.asBlob

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### battle_modifiers_common.battle_modifiers.DataSection.asBool

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### battle_modifiers_common.battle_modifiers.DataSection.asFloat

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### battle_modifiers_common.battle_modifiers.DataSection.asInt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### battle_modifiers_common.battle_modifiers.DataSection.asInt64

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### battle_modifiers_common.battle_modifiers.DataSection.asMatrix

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### battle_modifiers_common.battle_modifiers.DataSection.asString

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### battle_modifiers_common.battle_modifiers.DataSection.asVector2

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### battle_modifiers_common.battle_modifiers.DataSection.asVector3

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### battle_modifiers_common.battle_modifiers.DataSection.asVector4

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### battle_modifiers_common.battle_modifiers.DataSection.asWideString

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### battle_modifiers_common.battle_modifiers.DataSection.child

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

child(self: ResMgr.DataSection, arg0: int) -> object

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, XML and Game Configuration

### battle_modifiers_common.battle_modifiers.DataSection.childName

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

childName(self: ResMgr.DataSection, arg0: int) -> unicode

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Localization and Text, XML and Game Configuration

### battle_modifiers_common.battle_modifiers.DataSection.cleanName

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

cleanName(self: ResMgr.DataSection) -> int

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, XML and Game Configuration

### battle_modifiers_common.battle_modifiers.DataSection.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

copy(self: ResMgr.DataSection, arg0: ResMgr.DataSection) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, XML and Game Configuration

### battle_modifiers_common.battle_modifiers.DataSection.copyToZip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

copyToZip(self: ResMgr.DataSection) -> tuple

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, XML and Game Configuration

### battle_modifiers_common.battle_modifiers.DataSection.createSection

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

createSection(self: ResMgr.DataSection, arg0: unicode) -> object

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Localization and Text, XML and Game Configuration

### battle_modifiers_common.battle_modifiers.DataSection.createSectionFromString

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

createSectionFromString(self: ResMgr.DataSection, arg0: unicode) -> object

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Localization and Text, XML and Game Configuration

### battle_modifiers_common.battle_modifiers.DataSection.deleteSection

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

deleteSection(self: ResMgr.DataSection, arg0: Union[unicode, ResMgr.DataSection]) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Localization and Text, XML and Game Configuration

### battle_modifiers_common.battle_modifiers.DataSection.getFirstIndex

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getFirstIndex(self: ResMgr.DataSection, arg0: unicode) -> int

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Localization and Text, XML and Game Configuration

### battle_modifiers_common.battle_modifiers.DataSection.has_key

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

has_key(self: ResMgr.DataSection, arg0: unicode) -> int

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Localization and Text, XML and Game Configuration

### battle_modifiers_common.battle_modifiers.DataSection.insertSection

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

insertSection(self: ResMgr.DataSection, arg0: unicode, arg1: int) -> object

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Localization and Text, XML and Game Configuration

### battle_modifiers_common.battle_modifiers.DataSection.isAttribute

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Resources and Configuration

### battle_modifiers_common.battle_modifiers.DataSection.isNameClean

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

isNameClean(self: ResMgr.DataSection) -> int

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, XML and Game Configuration

### battle_modifiers_common.battle_modifiers.DataSection.items

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

items(self: ResMgr.DataSection) -> list

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, XML and Game Configuration

### battle_modifiers_common.battle_modifiers.DataSection.keys

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

keys(self: ResMgr.DataSection) -> list

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, XML and Game Configuration

### battle_modifiers_common.battle_modifiers.DataSection.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### battle_modifiers_common.battle_modifiers.DataSection.parentSection

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

parentSection(self: ResMgr.DataSection) -> ResMgr.DataSection

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, XML and Game Configuration

### battle_modifiers_common.battle_modifiers.DataSection.readBlob

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readBlob(self: ResMgr.DataSection, path: unicode, default: Optional[unicode] = None) -> unicode

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, File System and Packages, Localization and Text

### battle_modifiers_common.battle_modifiers.DataSection.readBool

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readBool(self: ResMgr.DataSection, path: unicode, default: Optional[bool] = None) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, File System and Packages, Localization and Text

### battle_modifiers_common.battle_modifiers.DataSection.readFloat

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readFloat(self: ResMgr.DataSection, path: unicode, default: Optional[float] = None) -> float

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, File System and Packages, Localization and Text

### battle_modifiers_common.battle_modifiers.DataSection.readFloats

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readFloats(self: ResMgr.DataSection, arg0: unicode) -> tuple

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Localization and Text, XML and Game Configuration

### battle_modifiers_common.battle_modifiers.DataSection.readInt

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readInt(self: ResMgr.DataSection, path: unicode, default: Optional[int] = None) -> int

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, File System and Packages, Localization and Text

### battle_modifiers_common.battle_modifiers.DataSection.readInt64

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readInt64(self: ResMgr.DataSection, path: unicode, default: Optional[int] = None) -> int

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, File System and Packages, Localization and Text

### battle_modifiers_common.battle_modifiers.DataSection.readInts

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readInts(self: ResMgr.DataSection, arg0: unicode) -> tuple

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Localization and Text, XML and Game Configuration

### battle_modifiers_common.battle_modifiers.DataSection.readMatrix

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readMatrix(self: ResMgr.DataSection, path: unicode, default: Optional[Matrix] = None) -> Matrix

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, File System and Packages, Localization and Text

### battle_modifiers_common.battle_modifiers.DataSection.readString

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readString(self: ResMgr.DataSection, path: unicode, default: Optional[unicode] = None) -> str

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, File System and Packages, Localization and Text

### battle_modifiers_common.battle_modifiers.DataSection.readStrings

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readStrings(self: ResMgr.DataSection, arg0: unicode) -> tuple

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Localization and Text, XML and Game Configuration

### battle_modifiers_common.battle_modifiers.DataSection.readVector2

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readVector2(self: ResMgr.DataSection, path: unicode, default: Optional[Vector2] = None) -> Vector2

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, File System and Packages, Localization and Text

### battle_modifiers_common.battle_modifiers.DataSection.readVector2s

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readVector2s(self: ResMgr.DataSection, arg0: unicode) -> tuple

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Localization and Text, XML and Game Configuration

### battle_modifiers_common.battle_modifiers.DataSection.readVector3

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readVector3(self: ResMgr.DataSection, path: unicode, default: Optional[Vector3] = None) -> Vector3

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, File System and Packages, Localization and Text

### battle_modifiers_common.battle_modifiers.DataSection.readVector3s

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readVector3s(self: ResMgr.DataSection, arg0: unicode) -> tuple

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Localization and Text, XML and Game Configuration

### battle_modifiers_common.battle_modifiers.DataSection.readVector4

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readVector4(self: ResMgr.DataSection, path: unicode, default: Optional[Vector4] = None) -> Vector4

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, File System and Packages, Localization and Text

### battle_modifiers_common.battle_modifiers.DataSection.readVector4s

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readVector4s(self: ResMgr.DataSection, arg0: unicode) -> tuple

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Localization and Text, XML and Game Configuration

### battle_modifiers_common.battle_modifiers.DataSection.readWideString

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readWideString(self: ResMgr.DataSection, path: unicode, default: Optional[unicode] = None) -> unicode

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, File System and Packages, Localization and Text

### battle_modifiers_common.battle_modifiers.DataSection.readWideStrings

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

readWideStrings(self: ResMgr.DataSection, arg0: unicode) -> tuple

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Localization and Text, XML and Game Configuration

### battle_modifiers_common.battle_modifiers.DataSection.references

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### battle_modifiers_common.battle_modifiers.DataSection.rootSection

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

rootSection(self: ResMgr.DataSection) -> ResMgr.DataSection

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, XML and Game Configuration

### battle_modifiers_common.battle_modifiers.DataSection.save

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

save(self: ResMgr.DataSection, path: unicode = u'') -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, File System and Packages, Localization and Text

### battle_modifiers_common.battle_modifiers.DataSection.values

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

values(self: ResMgr.DataSection) -> list

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, XML and Game Configuration

### battle_modifiers_common.battle_modifiers.DataSection.write

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

write(self: ResMgr.DataSection, arg0: unicode, arg1: Union[unicode, unicode, int, int, float, Vector2, Vector3, Vector4, Matrix, bool]) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Localization and Text, XML and Game Configuration

### battle_modifiers_common.battle_modifiers.DataSection.writeBlob

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeBlob(self: ResMgr.DataSection, arg0: unicode, arg1: unicode) -> object

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Localization and Text, XML and Game Configuration

### battle_modifiers_common.battle_modifiers.DataSection.writeBool

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeBool(self: ResMgr.DataSection, arg0: unicode, arg1: bool) -> object

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Localization and Text, XML and Game Configuration

### battle_modifiers_common.battle_modifiers.DataSection.writeFloat

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeFloat(self: ResMgr.DataSection, arg0: unicode, arg1: float) -> object

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Localization and Text, XML and Game Configuration

### battle_modifiers_common.battle_modifiers.DataSection.writeFloats

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeFloats(self: ResMgr.DataSection, arg0: unicode, arg1: List[float]) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Localization and Text, XML and Game Configuration

### battle_modifiers_common.battle_modifiers.DataSection.writeInt

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeInt(self: ResMgr.DataSection, arg0: unicode, arg1: int) -> object

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Localization and Text, XML and Game Configuration

### battle_modifiers_common.battle_modifiers.DataSection.writeInt64

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeInt64(self: ResMgr.DataSection, arg0: unicode, arg1: int) -> object

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Localization and Text, XML and Game Configuration

### battle_modifiers_common.battle_modifiers.DataSection.writeInts

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeInts(self: ResMgr.DataSection, arg0: unicode, arg1: List[int]) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Localization and Text, XML and Game Configuration

### battle_modifiers_common.battle_modifiers.DataSection.writeMatrix

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeMatrix(self: ResMgr.DataSection, arg0: unicode, arg1: Matrix) -> object

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Localization and Text, XML and Game Configuration

### battle_modifiers_common.battle_modifiers.DataSection.writeString

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeString(self: ResMgr.DataSection, arg0: unicode, arg1: unicode) -> object

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Localization and Text, XML and Game Configuration

### battle_modifiers_common.battle_modifiers.DataSection.writeStrings

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeStrings(self: ResMgr.DataSection, arg0: unicode, arg1: List[unicode]) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Localization and Text, XML and Game Configuration

### battle_modifiers_common.battle_modifiers.DataSection.writeVector2

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeVector2(self: ResMgr.DataSection, arg0: unicode, arg1: Vector2) -> object

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Localization and Text, XML and Game Configuration

### battle_modifiers_common.battle_modifiers.DataSection.writeVector2s

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeVector2s(self: ResMgr.DataSection, arg0: unicode, arg1: List[Vector2]) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Localization and Text, XML and Game Configuration

### battle_modifiers_common.battle_modifiers.DataSection.writeVector3

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeVector3(self: ResMgr.DataSection, arg0: unicode, arg1: Vector3) -> object

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Localization and Text, XML and Game Configuration

### battle_modifiers_common.battle_modifiers.DataSection.writeVector3s

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeVector3s(self: ResMgr.DataSection, arg0: unicode, arg1: List[Vector3]) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Localization and Text, XML and Game Configuration

### battle_modifiers_common.battle_modifiers.DataSection.writeVector4

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeVector4(self: ResMgr.DataSection, arg0: unicode, arg1: Vector4) -> object

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Localization and Text, XML and Game Configuration

### battle_modifiers_common.battle_modifiers.DataSection.writeWideString

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeWideString(self: ResMgr.DataSection, arg0: unicode, arg1: unicode) -> object

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Localization and Text, XML and Game Configuration

### battle_modifiers_common.battle_modifiers.DataSection.writeWideStrings

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writeWideStrings(self: ResMgr.DataSection, arg0: unicode, arg1: List[unicode]) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Localization and Text, XML and Game Configuration

### battle_modifiers_common.battle_modifiers.DataSection.writewriteVector4sBlob

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

writewriteVector4sBlob(self: ResMgr.DataSection, arg0: unicode, arg1: List[Vector4]) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_common.battle_modifiers.DataSection"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Localization and Text, XML and Game Configuration

### battle_modifiers_common.battle_modifiers.Dict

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
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_common.battle_modifiers.Dict._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_common.battle_modifiers.Dict"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_common.battle_modifiers.EXT_DATA_MODIFIERS_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

battleModifiers

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_common.battle_modifiers.List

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

### battle_modifiers_common.battle_modifiers.List._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_common.battle_modifiers.List"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_common.battle_modifiers.ModifierScope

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

### battle_modifiers_common.battle_modifiers.ModifiersContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_ModifiersContext__modificationCtx", 
    "_ModifiersContext__modifiers", 
    "modificationCtx", 
    "modifiers"
  ], 
  "bases": [
    "future.types.newobject.newobject"
  ]
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### battle_modifiers_common.battle_modifiers.ModifiersContext.modificationCtx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_modifiers_common.battle_modifiers.ModifiersContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### battle_modifiers_common.battle_modifiers.ModifiersContext.modifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_modifiers_common.battle_modifiers.ModifiersContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### battle_modifiers_common.battle_modifiers.Optional

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_common.battle_modifiers.PIERCING_POWER_INTERPOLATION_DIST_FIRST

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

50.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, Penetration and Ricochets

### battle_modifiers_common.battle_modifiers.PIERCING_POWER_INTERPOLATION_DIST_LAST

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

500.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, Penetration and Ricochets

### battle_modifiers_common.battle_modifiers.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_common.battle_modifiers.Tuple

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

### battle_modifiers_common.battle_modifiers.Tuple._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_common.battle_modifiers.Tuple"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_common.battle_modifiers.Union

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_common.battle_modifiers.getDevGlobalModifiers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_common.battle_modifiers.object

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_common.battle_modifiers.object.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_common.battle_modifiers.object"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_common.battle_modifiers.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_modifiers_common.battle_modifiers.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- battle_modifiers_common.battle_modifiers.ModifierScope - **INHERITS** -> future.types.newobject.newobject (Runtime class __bases__)
- battle_modifiers_common.battle_modifiers.BattleParams - **INHERITS** -> future.types.newobject.newobject (Runtime class __bases__)
- battle_modifiers_common.battle_modifiers.object - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_modifiers_common.battle_modifiers.object - **DECLARES_METHOD** -> battle_modifiers_common.battle_modifiers.object.next (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.List - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- battle_modifiers_common.battle_modifiers.List - **INHERITS** -> typing.MutableSequence (Runtime class __bases__)
- battle_modifiers_common.battle_modifiers.List - **DECLARES_METHOD** -> battle_modifiers_common.battle_modifiers.List._gorg (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.ModifiersContext - **INHERITS** -> future.types.newobject.newobject (Runtime class __bases__)
- battle_modifiers_common.battle_modifiers.ModifiersContext - **DECLARES_PROPERTY** -> battle_modifiers_common.battle_modifiers.ModifiersContext.modificationCtx (Runtime property descriptor)
- battle_modifiers_common.battle_modifiers.ModifiersContext - **DECLARES_PROPERTY** -> battle_modifiers_common.battle_modifiers.ModifiersContext.modifiers (Runtime property descriptor)
- battle_modifiers_common.battle_modifiers.Dict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- battle_modifiers_common.battle_modifiers.Dict - **INHERITS** -> typing.MutableMapping (Runtime class __bases__)
- battle_modifiers_common.battle_modifiers.Dict - **DECLARES_METHOD** -> battle_modifiers_common.battle_modifiers.Dict._gorg (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- battle_modifiers_common.battle_modifiers.DataSection - **DECLARES_PROPERTY** -> battle_modifiers_common.battle_modifiers.DataSection.asMatrix (Runtime property descriptor)
- battle_modifiers_common.battle_modifiers.DataSection - **DECLARES_PROPERTY** -> battle_modifiers_common.battle_modifiers.DataSection.asBlob (Runtime property descriptor)
- battle_modifiers_common.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_common.battle_modifiers.DataSection.writeVector2s (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_common.battle_modifiers.DataSection.writeString (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_common.battle_modifiers.DataSection.copyToZip (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_common.battle_modifiers.DataSection.writeWideStrings (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_common.battle_modifiers.DataSection.readVector3 (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_common.battle_modifiers.DataSection.writeInt64 (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_common.battle_modifiers.DataSection.childName (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_common.battle_modifiers.DataSection.getFirstIndex (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_common.battle_modifiers.DataSection.has_key (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_common.battle_modifiers.DataSection.readWideString (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection - **DECLARES_PROPERTY** -> battle_modifiers_common.battle_modifiers.DataSection.asString (Runtime property descriptor)
- battle_modifiers_common.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_common.battle_modifiers.DataSection.readMatrix (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_common.battle_modifiers.DataSection.write (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection - **DECLARES_PROPERTY** -> battle_modifiers_common.battle_modifiers.DataSection.asVector4 (Runtime property descriptor)
- battle_modifiers_common.battle_modifiers.DataSection - **DECLARES_PROPERTY** -> battle_modifiers_common.battle_modifiers.DataSection.asFloat (Runtime property descriptor)
- battle_modifiers_common.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_common.battle_modifiers.DataSection.readVector4s (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_common.battle_modifiers.DataSection.readFloat (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_common.battle_modifiers.DataSection.readInt64 (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_common.battle_modifiers.DataSection.writeMatrix (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_common.battle_modifiers.DataSection.cleanName (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_common.battle_modifiers.DataSection.writeBool (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_common.battle_modifiers.DataSection.readInt (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_common.battle_modifiers.DataSection.readWideStrings (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_common.battle_modifiers.DataSection.writeVector3 (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection - **DECLARES_PROPERTY** -> battle_modifiers_common.battle_modifiers.DataSection.asVector2 (Runtime property descriptor)
- battle_modifiers_common.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_common.battle_modifiers.DataSection.readBlob (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_common.battle_modifiers.DataSection.writeFloats (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_common.battle_modifiers.DataSection.writeVector4 (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_common.battle_modifiers.DataSection.readBool (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_common.battle_modifiers.DataSection.readFloats (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_common.battle_modifiers.DataSection.createSection (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_common.battle_modifiers.DataSection.readStrings (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection - **DECLARES_PROPERTY** -> battle_modifiers_common.battle_modifiers.DataSection.asVector3 (Runtime property descriptor)
- battle_modifiers_common.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_common.battle_modifiers.DataSection.parentSection (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection - **DECLARES_PROPERTY** -> battle_modifiers_common.battle_modifiers.DataSection.asWideString (Runtime property descriptor)
- battle_modifiers_common.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_common.battle_modifiers.DataSection.writeVector3s (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection - **DECLARES_PROPERTY** -> battle_modifiers_common.battle_modifiers.DataSection.name (Runtime property descriptor)
- battle_modifiers_common.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_common.battle_modifiers.DataSection.keys (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_common.battle_modifiers.DataSection.readVector4 (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_common.battle_modifiers.DataSection.readVector2 (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection - **DECLARES_PROPERTY** -> battle_modifiers_common.battle_modifiers.DataSection.isAttribute (Runtime property descriptor)
- battle_modifiers_common.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_common.battle_modifiers.DataSection.writeStrings (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_common.battle_modifiers.DataSection.readInts (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_common.battle_modifiers.DataSection.insertSection (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_common.battle_modifiers.DataSection.createSectionFromString (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_common.battle_modifiers.DataSection.copy (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_common.battle_modifiers.DataSection.readString (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection - **DECLARES_PROPERTY** -> battle_modifiers_common.battle_modifiers.DataSection.asBinary (Runtime property descriptor)
- battle_modifiers_common.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_common.battle_modifiers.DataSection.child (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_common.battle_modifiers.DataSection.save (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection - **DECLARES_PROPERTY** -> battle_modifiers_common.battle_modifiers.DataSection.asBool (Runtime property descriptor)
- battle_modifiers_common.battle_modifiers.DataSection - **DECLARES_PROPERTY** -> battle_modifiers_common.battle_modifiers.DataSection.asInt64 (Runtime property descriptor)
- battle_modifiers_common.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_common.battle_modifiers.DataSection.deleteSection (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_common.battle_modifiers.DataSection.items (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_common.battle_modifiers.DataSection.isNameClean (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_common.battle_modifiers.DataSection.writeWideString (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_common.battle_modifiers.DataSection.rootSection (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_common.battle_modifiers.DataSection.writeBlob (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_common.battle_modifiers.DataSection.writeVector2 (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_common.battle_modifiers.DataSection.writewriteVector4sBlob (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_common.battle_modifiers.DataSection.values (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_common.battle_modifiers.DataSection.writeFloat (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_common.battle_modifiers.DataSection.writeInt (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection - **DECLARES_PROPERTY** -> battle_modifiers_common.battle_modifiers.DataSection.references (Runtime property descriptor)
- battle_modifiers_common.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_common.battle_modifiers.DataSection.readVector3s (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_common.battle_modifiers.DataSection.writeInts (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.DataSection - **DECLARES_PROPERTY** -> battle_modifiers_common.battle_modifiers.DataSection.asInt (Runtime property descriptor)
- battle_modifiers_common.battle_modifiers.DataSection - **DECLARES_METHOD** -> battle_modifiers_common.battle_modifiers.DataSection.readVector2s (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.Tuple - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- battle_modifiers_common.battle_modifiers.Tuple - **DECLARES_METHOD** -> battle_modifiers_common.battle_modifiers.Tuple._gorg (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.ConstantsSet - **INHERITS** -> future.types.newobject.newobject (Runtime class __bases__)
- battle_modifiers_common.battle_modifiers.BattleModifiers - **INHERITS** -> future.types.newobject.newobject (Runtime class __bases__)
- battle_modifiers_common.battle_modifiers.BattleModifiers - **DECLARES_METHOD** -> battle_modifiers_common.battle_modifiers.BattleModifiers.retrieveDescr (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.BattleModifiers - **DECLARES_METHOD** -> battle_modifiers_common.battle_modifiers.BattleModifiers.get (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.BattleModifiers - **DECLARES_METHOD** -> battle_modifiers_common.battle_modifiers.BattleModifiers.domain (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.BattleModifiers - **DECLARES_METHOD** -> battle_modifiers_common.battle_modifiers.BattleModifiers.getConstantsModification (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.BattleModifiers - **DECLARES_METHOD** -> battle_modifiers_common.battle_modifiers.BattleModifiers.getVsePlansByAspect (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.BattleModifiers - **DECLARES_METHOD** -> battle_modifiers_common.battle_modifiers.BattleModifiers.id (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.BattleModifiers - **DECLARES_METHOD** -> battle_modifiers_common.battle_modifiers.BattleModifiers.haveScope (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.BattleModifiers - **DECLARES_METHOD** -> battle_modifiers_common.battle_modifiers.BattleModifiers.descr (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.BattleModifiers - **DECLARES_METHOD** -> battle_modifiers_common.battle_modifiers.BattleModifiers.getVehicleModification (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.BattleModifiers - **DECLARES_METHOD** -> battle_modifiers_common.battle_modifiers.BattleModifiers.clearVehicleModifications (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.BattleModifiers - **DECLARES_METHOD** -> battle_modifiers_common.battle_modifiers.BattleModifiers.haveDomain (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.BattleModifiers - **DECLARES_METHOD** -> battle_modifiers_common.battle_modifiers.BattleModifiers.getConstantsOriginal (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.BattleModifiers - **DECLARES_METHOD** -> battle_modifiers_common.battle_modifiers.BattleModifiers.scope (Runtime class dictionary)
- battle_modifiers_common.battle_modifiers.BattleModifiers - **DECLARES_METHOD** -> battle_modifiers_common.battle_modifiers.BattleModifiers.clearConstantsModifications (Runtime class dictionary)