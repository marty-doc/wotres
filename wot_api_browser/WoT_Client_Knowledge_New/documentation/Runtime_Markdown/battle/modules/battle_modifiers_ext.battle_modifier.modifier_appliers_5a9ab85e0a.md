# battle_modifiers_ext.battle_modifier.modifier_appliers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/battle_modifiers_ext.battle_modifier.modifier_appliers
- **Objects:** 41
- **Updated:** 2026-12-02 10:57:30

## Objects

### battle_modifiers_ext.battle_modifier.modifier_appliers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifier/modifier_appliers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 45, 
  "attribute_names": [
    "Any", 
    "BattleParams", 
    "DataType", 
    "Dict", 
    "List", 
    "ModifiersWithRemapping", 
    "Optional", 
    "Stun", 
    "TYPE_CHECKING", 
    "Union", 
    "UseType", 
    "VEHICLE_HEALTH_DECIMALS", 
    "WWTripleSoundConfig", 
    "_customAppliers", 
    "_dataTypeAppliers", 
    "_defaultAdd", 
    "_defaultMul", 
    "_defaultVal", 
    "_engineSoundsApplier", 
    "_exhaustEffectsApplier", 
    "_gunEffectsApplier", 
    "_gunPrefabEffectsApplier", 
    "_gunPrefabsApplier", 
    "_rootPrefabsMechanicEffectsApplier", 
    "_shellStunApplier", 
    "_shotEffectsApplier", 
    "_shotPrefabEffectsApplier", 
    "_soundNotificationsApplier", 
    "_vehicleEffectsApplier", 
    "absolute_import", 
    "ceilTo", 
    "chain", 
    "copy", 
    "g_cache", 
    "makeUseTypeMethods", 
    "registerParamAppliers", 
    "remappings_cache", 
    "round_py2_style_int", 
    "viewitems"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifier.modifier_appliers.Any

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifier.modifier_appliers.BattleParams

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

### battle_modifiers_ext.battle_modifier.modifier_appliers.DataType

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

### battle_modifiers_ext.battle_modifier.modifier_appliers.Dict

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

### battle_modifiers_ext.battle_modifier.modifier_appliers.Dict._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_appliers.Dict"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifier.modifier_appliers.List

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

### battle_modifiers_ext.battle_modifier.modifier_appliers.List._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_appliers.List"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifier.modifier_appliers.ModifiersWithRemapping

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ALL", 
    "EXHAUST_EFFECTS", 
    "GUN_EFFECTS", 
    "GUN_MAIN_PREFAB", 
    "GUN_PREFAB_EFFECTS", 
    "ROOT_PREFABS_MECHANIC_EFFECTS", 
    "SHOT_EFFECTS", 
    "SHOT_PREFAB_EFFECTS", 
    "SOUND_NOTIFICATIONS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifier.modifier_appliers.Optional

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifier.modifier_appliers.Stun

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "damageDurationCoeff", 
    "damageEffectCoeff", 
    "guaranteedStunDuration", 
    "guaranteedStunEffect", 
    "stunDuration", 
    "stunFactor", 
    "stunRadius"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifier.modifier_appliers.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifier.modifier_appliers.Union

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifier.modifier_appliers.UseType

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

### battle_modifiers_ext.battle_modifier.modifier_appliers.VEHICLE_HEALTH_DECIMALS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Vehicles

### battle_modifiers_ext.battle_modifier.modifier_appliers.WWTripleSoundConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_WWTripleSoundConfig__eventNames", 
    "_configure", 
    "getEvents", 
    "isEmpty"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Resources and Configuration

### battle_modifiers_ext.battle_modifier.modifier_appliers.WWTripleSoundConfig._configure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, wwsound, wwsoundPC, wwsoundNPC)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_appliers.WWTripleSoundConfig"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Resources and Configuration

### battle_modifiers_ext.battle_modifier.modifier_appliers.WWTripleSoundConfig.getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_appliers.WWTripleSoundConfig"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers, Resources and Configuration

### battle_modifiers_ext.battle_modifier.modifier_appliers.WWTripleSoundConfig.isEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_appliers.WWTripleSoundConfig"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Resources and Configuration

### battle_modifiers_ext.battle_modifier.modifier_appliers._defaultAdd

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifier.modifier_appliers._defaultMul

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifier.modifier_appliers._defaultVal

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifier.modifier_appliers._engineSoundsApplier

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Equipment and Consumables

### battle_modifiers_ext.battle_modifier.modifier_appliers._exhaustEffectsApplier

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### battle_modifiers_ext.battle_modifier.modifier_appliers._gunEffectsApplier

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### battle_modifiers_ext.battle_modifier.modifier_appliers._gunPrefabEffectsApplier

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### battle_modifiers_ext.battle_modifier.modifier_appliers._gunPrefabsApplier

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifier.modifier_appliers._rootPrefabsMechanicEffectsApplier

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### battle_modifiers_ext.battle_modifier.modifier_appliers._shellStunApplier

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### battle_modifiers_ext.battle_modifier.modifier_appliers._shotEffectsApplier

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### battle_modifiers_ext.battle_modifier.modifier_appliers._shotPrefabEffectsApplier

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### battle_modifiers_ext.battle_modifier.modifier_appliers._soundNotificationsApplier

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Social Features and Communication

### battle_modifiers_ext.battle_modifier.modifier_appliers._vehicleEffectsApplier

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Vehicles

### battle_modifiers_ext.battle_modifier.modifier_appliers.ceilTo

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifier.modifier_appliers.chain

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifier.modifier_appliers.chain.from_iterable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

chain.from_iterable(iterable) --> chain object

Alternate chain() constructor taking a single iterable argument
that evaluates lazily.

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_appliers.chain"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifier.modifier_appliers.chain.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.battle_modifier.modifier_appliers.chain"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifier.modifier_appliers.makeUseTypeMethods

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifier.modifier_appliers.registerParamAppliers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (paramId, dataType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.battle_modifier.modifier_appliers.round_py2_style_int

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables

### battle_modifiers_ext.battle_modifier.modifier_appliers.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- battle_modifiers_ext.battle_modifier.modifier_appliers.BattleParams - **INHERITS** -> future.types.newobject.newobject (Runtime class __bases__)
- battle_modifiers_ext.battle_modifier.modifier_appliers.List - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- battle_modifiers_ext.battle_modifier.modifier_appliers.List - **INHERITS** -> typing.MutableSequence (Runtime class __bases__)
- battle_modifiers_ext.battle_modifier.modifier_appliers.List - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifier.modifier_appliers.List._gorg (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_appliers.ModifiersWithRemapping - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.battle_modifier.modifier_appliers.Dict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- battle_modifiers_ext.battle_modifier.modifier_appliers.Dict - **INHERITS** -> typing.MutableMapping (Runtime class __bases__)
- battle_modifiers_ext.battle_modifier.modifier_appliers.Dict - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifier.modifier_appliers.Dict._gorg (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_appliers.WWTripleSoundConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.battle_modifier.modifier_appliers.WWTripleSoundConfig - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifier.modifier_appliers.WWTripleSoundConfig.isEmpty (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_appliers.WWTripleSoundConfig - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifier.modifier_appliers.WWTripleSoundConfig.getEvents (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_appliers.WWTripleSoundConfig - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifier.modifier_appliers.WWTripleSoundConfig._configure (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_appliers - **IMPORTS** -> copy (Runtime module namespace reference)
- battle_modifiers_ext.battle_modifier.modifier_appliers.Stun - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.battle_modifier.modifier_appliers.chain - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.battle_modifier.modifier_appliers.chain - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifier.modifier_appliers.chain.from_iterable (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_appliers.chain - **DECLARES_METHOD** -> battle_modifiers_ext.battle_modifier.modifier_appliers.chain.next (Runtime class dictionary)
- battle_modifiers_ext.battle_modifier.modifier_appliers.DataType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.battle_modifier.modifier_appliers - **IMPORTS** -> battle_modifiers_ext.remappings_cache (Runtime module namespace reference)
- battle_modifiers_ext.battle_modifier.modifier_appliers.UseType - **INHERITS** -> __builtin__.object (Runtime class __bases__)