# battle_modifiers_ext.battle_modifier.modifier_readers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/battle_modifiers_ext.battle_modifier.modifier_readers
- **Objects:** 25
- **Updated:** 2026-12-02 10:57:30

## Objects

### battle_modifiers_ext.battle_modifier.modifier_readers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_readers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "ARENA_BONUS_TYPE_NAMES", 
    "BattleParams", 
    "DamageAbsorptionLabelToType", 
    "DataType", 
    "KMH_TO_MS", 
    "MS_TO_KMH", 
    "SoftException", 
    "UseType", 
    "_customReaders", 
    "_damageAbsorptionReader", 
    "_dataTypeReaders", 
    "_radiansType", 
    "_readDict", 
    "_readFloat", 
    "_readGoldReserveGains", 
    "_readInt", 
    "_readString", 
    "_readToDegrees", 
    "_readToKMH", 
    "_readToMS", 
    "_readToRadians", 
    "_readVisualScriptPlan", 
    "_speedType", 
    "absolute_import", 
    "degrees", 
    "g_cache", 
    "gun_readers", 
    "makeUseTypeMethods", 
    "radians", 
    "readBonusCapsOverrides", 
    "readCrystalRewards", 
    "readPostMortemSection", 
    "registerParamReaders", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifier.modifier_readers.BattleParams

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

### battle_modifiers_ext.battle_modifier.modifier_readers.DataType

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

### battle_modifiers_ext.battle_modifier.modifier_readers.KMH_TO_MS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.27778

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifier.modifier_readers.MS_TO_KMH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3.5999712

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifier.modifier_readers.SoftException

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

### battle_modifiers_ext.battle_modifier.modifier_readers.UseType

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

### battle_modifiers_ext.battle_modifier.modifier_readers._damageAbsorptionReader

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dataSection)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### battle_modifiers_ext.battle_modifier.modifier_readers._readDict

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dataSection)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifier.modifier_readers._readFloat

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dataSection)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifier.modifier_readers._readGoldReserveGains

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifier.modifier_readers._readInt

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dataSection)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifier.modifier_readers._readString

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dataSection)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifier.modifier_readers._readToDegrees

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dataSection)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifier.modifier_readers._readToKMH

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dataSection)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifier.modifier_readers._readToMS

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dataSection)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifier.modifier_readers._readToRadians

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dataSection)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifier.modifier_readers._readVisualScriptPlan

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dataSection)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifier.modifier_readers.degrees

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

degrees(x)

Convert angle x from radians to degrees.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifier.modifier_readers.makeUseTypeMethods

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifier.modifier_readers.radians

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

radians(x)

Convert angle x from degrees to radians.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifier.modifier_readers.readBonusCapsOverrides

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifier.modifier_readers.readCrystalRewards

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### battle_modifiers_ext.battle_modifier.modifier_readers.readPostMortemSection

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### battle_modifiers_ext.battle_modifier.modifier_readers.registerParamReaders

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (paramId, dataType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- battle_modifiers_ext.battle_modifier.modifier_readers.BattleParams - **INHERITS** -> future.types.newobject.newobject (Runtime class __bases__)
- battle_modifiers_ext.battle_modifier.modifier_readers.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- battle_modifiers_ext.battle_modifier.modifier_readers - **IMPORTS** -> items.readers.gun_readers (Runtime module namespace reference)
- battle_modifiers_ext.battle_modifier.modifier_readers.UseType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.battle_modifier.modifier_readers.DataType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.battle_modifier.modifier_readers - **IMPORTS** -> typing (Runtime module namespace reference)