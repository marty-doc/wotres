# gui.shared.items_parameters.shell_params

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Ballistics and Shells
- **Identifier:** REPL://module/gui.shared.items_parameters.shell_params
- **Objects:** 92
- **Updated:** 2026-12-02 11:17:05

## Objects

### gui.shared.items_parameters.shell_params

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/items_parameters/shell_params.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 53, 
  "attribute_names": [
    "AUTOCANNON_SHOT_DISTANCE", 
    "AVG_DAMAGE_PER_SECOND", 
    "BASE_SHELL_PARAMETERS", 
    "CRITICAL_HIT_CHANCE", 
    "CompatibleParams", 
    "CriticalHitChanceType", 
    "DAMAGE_PROP_NAME", 
    "EPSILON", 
    "IntEnum", 
    "MODERN_HE_PIERCING_POWER_REDUCTION_FACTOR_FOR_SHIELDS", 
    "NORMALIZATION_ANGLE", 
    "NO_DATA", 
    "OrderedDict", 
    "PENETRATION_LOSS", 
    "PIERCING_DISTANCES", 
    "PIERCING_POWER_PROP_NAME", 
    "ParamsDictProxy", 
    "RICOCHET_ANGLE", 
    "SHELL_MECHANICS_TYPE", 
    "SHELL_MECHANIC_ADDITIONAL_PARAMETERS", 
    "SHELL_TYPES", 
    "ShellParams", 
    "VehicleMechanicKeys", 
    "_SHELL_KINDS", 
    "_average", 
    "_isDifferentValues", 
    "absolute_import", 
    "calcShellParams", 
    "computePiercingPowerAtDist", 
    "division", 
    "getBasicShell", 
    "getBustleFeedDamage", 
    "getMechanicParameters", 
    "getShellCalibrationDamage", 
    "getShellCalibrationPiercingPower", 
    "getShellDescriptors", 
    "getShellImpactParams", 
    "isBustleFeedShotGun", 
    "isShellCalibration", 
    "isStunParamVisible", 
    "iteritems", 
    "math", 
    "old_div", 
    "round_py2_style", 
    "round_py2_style_int", 
    "typing", 
    "vehicles"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_params.AUTOCANNON_SHOT_DISTANCE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

400

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_params.AVG_DAMAGE_PER_SECOND

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

avgDamagePerSecond

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_params.CRITICAL_HIT_CHANCE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

criticalHitChance

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_params.CompatibleParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getCompatible", 
    "compatibles"
  ], 
  "bases": [
    "gui.shared.items_parameters.base_params.ParameterBase"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_params.CompatibleParams._getCompatible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.shell_params.CompatibleParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_params.CompatibleParams.compatibles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.shell_params.CompatibleParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_params.CriticalHitChanceType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "DECREASED", 
    "INCREASED", 
    "STANDARD", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_params.CriticalHitChanceType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.shell_params.CriticalHitChanceType"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Localization and Text

### gui.shared.items_parameters.shell_params.DAMAGE_PROP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

damage

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_params.EPSILON

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.0001

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_params.IntEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.int", 
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_params.IntEnum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.shell_params.IntEnum"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.shared.items_parameters.shell_params.MODERN_HE_PIERCING_POWER_REDUCTION_FACTOR_FOR_SHIELDS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Penetration and Ricochets

### gui.shared.items_parameters.shell_params.NORMALIZATION_ANGLE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

normalizationAngle

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Penetration and Ricochets

### gui.shared.items_parameters.shell_params.NO_DATA

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

no data

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_params.OrderedDict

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_params.OrderedDict.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.shell_params.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_params.OrderedDict.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.shell_params.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_params.OrderedDict.fromkeys

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.shell_params.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_params.OrderedDict.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.shell_params.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_params.OrderedDict.iteritems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.shell_params.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_params.OrderedDict.iterkeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.shell_params.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_params.OrderedDict.itervalues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.shell_params.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_params.OrderedDict.keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.shell_params.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_params.OrderedDict.move_to_end

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.shell_params.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_params.OrderedDict.pop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.shell_params.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_params.OrderedDict.popitem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.shell_params.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_params.OrderedDict.setdefault

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.shell_params.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_params.OrderedDict.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.shell_params.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_params.OrderedDict.values

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.shell_params.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_params.PENETRATION_LOSS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

penetrationLoss

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Penetration and Ricochets

### gui.shared.items_parameters.shell_params.PIERCING_POWER_PROP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

piercingPower

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Penetration and Ricochets

### gui.shared.items_parameters.shell_params.ParamsDictProxy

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_params.ParamsDictProxy._ParamsDictProxy__checkConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.shell_params.ParamsDictProxy"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_params.ParamsDictProxy._ParamsDictProxy__loadAllValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.shell_params.ParamsDictProxy"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_params.ParamsDictProxy.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.shell_params.ParamsDictProxy"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_params.ParamsDictProxy.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.shell_params.ParamsDictProxy"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_params.ParamsDictProxy.iteritems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.shell_params.ParamsDictProxy"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_params.ParamsDictProxy.keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.shell_params.ParamsDictProxy"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_params.ParamsDictProxy.pop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.shell_params.ParamsDictProxy"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_params.ParamsDictProxy.values

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.shell_params.ParamsDictProxy"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_params.RICOCHET_ANGLE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ricochetAngle

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Penetration and Ricochets

### gui.shared.items_parameters.shell_params.SHELL_MECHANICS_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "LEGACY", 
    "MODERN", 
    "NON_PIERCING_DAMAGE"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_params.SHELL_TYPES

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_params.ShellParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "_ShellParams__getShellDescriptor", 
    "_ShellParams__getShellType", 
    "_ShellParams__isModernHE", 
    "_extractRawParams", 
    "_getCompatible", 
    "avgDamage", 
    "avgDamagePerSecond", 
    "avgMutableDamage", 
    "avgPiercingPower", 
    "caliber", 
    "compatibles", 
    "criticalHitChance", 
    "damage", 
    "explosionRadius", 
    "getParamsDict", 
    "isBasic", 
    "maxShotDistance", 
    "normalizationAngle", 
    "penetrationLoss", 
    "piercingPower", 
    "piercingPowerTable", 
    "ricochetAngle", 
    "screensArmorMultiplier", 
    "shotSpeed", 
    "stunDurationList", 
    "stunMaxDuration", 
    "stunMinDuration"
  ], 
  "bases": [
    "gui.shared.items_parameters.base_params.CompatibleParams"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_params.ShellParams._ShellParams__getShellDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.shell_params.ShellParams"
}

**Additional Topics:** Equipment and Consumables, User Interface, Python API and Object Model, XML and Game Configuration

### gui.shared.items_parameters.shell_params.ShellParams._ShellParams__getShellType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.shell_params.ShellParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_params.ShellParams._ShellParams__isModernHE

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.shell_params.ShellParams"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_params.ShellParams._extractRawParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.shell_params.ShellParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_params.ShellParams._getCompatible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.shell_params.ShellParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_params.ShellParams.avgDamage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.shell_params.ShellParams"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_params.ShellParams.avgDamagePerSecond

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.shell_params.ShellParams"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_params.ShellParams.avgMutableDamage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.shell_params.ShellParams"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_params.ShellParams.avgPiercingPower

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.shell_params.ShellParams"
}

**Additional Topics:** Equipment and Consumables, User Interface, Penetration and Ricochets

### gui.shared.items_parameters.shell_params.ShellParams.caliber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.shell_params.ShellParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_params.ShellParams.compatibles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.shell_params.ShellParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_params.ShellParams.criticalHitChance

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.shell_params.ShellParams"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_params.ShellParams.damage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.shell_params.ShellParams"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_params.ShellParams.explosionRadius

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.shell_params.ShellParams"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_params.ShellParams.getParamsDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.items_parameters.shell_params.ShellParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_params.ShellParams.isBasic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.shell_params.ShellParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_params.ShellParams.maxShotDistance

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.shell_params.ShellParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_params.ShellParams.normalizationAngle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.shell_params.ShellParams"
}

**Additional Topics:** Equipment and Consumables, User Interface, Penetration and Ricochets

### gui.shared.items_parameters.shell_params.ShellParams.penetrationLoss

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.shell_params.ShellParams"
}

**Additional Topics:** Equipment and Consumables, User Interface, Penetration and Ricochets

### gui.shared.items_parameters.shell_params.ShellParams.piercingPower

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.shell_params.ShellParams"
}

**Additional Topics:** Equipment and Consumables, User Interface, Penetration and Ricochets

### gui.shared.items_parameters.shell_params.ShellParams.piercingPowerTable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.shell_params.ShellParams"
}

**Additional Topics:** Equipment and Consumables, User Interface, Penetration and Ricochets

### gui.shared.items_parameters.shell_params.ShellParams.ricochetAngle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.shell_params.ShellParams"
}

**Additional Topics:** Equipment and Consumables, User Interface, Penetration and Ricochets

### gui.shared.items_parameters.shell_params.ShellParams.screensArmorMultiplier

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.shell_params.ShellParams"
}

**Additional Topics:** User Interface, Armor and Protection, Equipment and Consumables

### gui.shared.items_parameters.shell_params.ShellParams.shotSpeed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.shell_params.ShellParams"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicle Physics and Movement

### gui.shared.items_parameters.shell_params.ShellParams.stunDurationList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.shell_params.ShellParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_params.ShellParams.stunMaxDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.shell_params.ShellParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_params.ShellParams.stunMinDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.shell_params.ShellParams"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_params.VehicleMechanicKeys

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

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.shared.items_parameters.shell_params._average

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (listOfNumbers)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_params._isDifferentValues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (paramName, parameters)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_params.calcShellParams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (descriptors)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_params.computePiercingPowerAtDist

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Penetration and Ricochets

### gui.shared.items_parameters.shell_params.getBasicShell

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_params.getBustleFeedDamage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehDescr, shellDescr, baseDamage)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_params.getMechanicParameters

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (mechanic, parameters)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_params.getShellCalibrationDamage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehDescr, shellDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_params.getShellCalibrationPiercingPower

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehDescr, shellDescr, basePiercingPower)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Penetration and Ricochets

### gui.shared.items_parameters.shell_params.getShellDescriptors

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (shellDescriptor, vehicleDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Python API and Object Model, XML and Game Configuration

### gui.shared.items_parameters.shell_params.getShellImpactParams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (shellType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_params.isBustleFeedShotGun

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (descr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_params.isShellCalibration

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (descr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_params.isStunParamVisible

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (shellDict)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_params.iteritems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_params.old_div

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (a, b)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_params.round_py2_style

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

### gui.shared.items_parameters.shell_params.round_py2_style_int

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface

## Relationships

- gui.shared.items_parameters.shell_params.OrderedDict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.shared.items_parameters.shell_params.OrderedDict - **INHERITS** -> _abcoll.MutableMapping (Runtime class __bases__)
- gui.shared.items_parameters.shell_params.OrderedDict - **DECLARES_METHOD** -> gui.shared.items_parameters.shell_params.OrderedDict.keys (Runtime class dictionary)
- gui.shared.items_parameters.shell_params.OrderedDict - **DECLARES_METHOD** -> gui.shared.items_parameters.shell_params.OrderedDict.iteritems (Runtime class dictionary)
- gui.shared.items_parameters.shell_params.OrderedDict - **DECLARES_METHOD** -> gui.shared.items_parameters.shell_params.OrderedDict.update (Runtime class dictionary)
- gui.shared.items_parameters.shell_params.OrderedDict - **DECLARES_METHOD** -> gui.shared.items_parameters.shell_params.OrderedDict.pop (Runtime class dictionary)
- gui.shared.items_parameters.shell_params.OrderedDict - **DECLARES_METHOD** -> gui.shared.items_parameters.shell_params.OrderedDict.move_to_end (Runtime class dictionary)
- gui.shared.items_parameters.shell_params.OrderedDict - **DECLARES_METHOD** -> gui.shared.items_parameters.shell_params.OrderedDict.popitem (Runtime class dictionary)
- gui.shared.items_parameters.shell_params.OrderedDict - **DECLARES_METHOD** -> gui.shared.items_parameters.shell_params.OrderedDict.copy (Runtime class dictionary)
- gui.shared.items_parameters.shell_params.OrderedDict - **DECLARES_METHOD** -> gui.shared.items_parameters.shell_params.OrderedDict.iterkeys (Runtime class dictionary)
- gui.shared.items_parameters.shell_params.OrderedDict - **DECLARES_METHOD** -> gui.shared.items_parameters.shell_params.OrderedDict.fromkeys (Runtime class dictionary)
- gui.shared.items_parameters.shell_params.OrderedDict - **DECLARES_METHOD** -> gui.shared.items_parameters.shell_params.OrderedDict.setdefault (Runtime class dictionary)
- gui.shared.items_parameters.shell_params.OrderedDict - **DECLARES_METHOD** -> gui.shared.items_parameters.shell_params.OrderedDict.items (Runtime class dictionary)
- gui.shared.items_parameters.shell_params.OrderedDict - **DECLARES_METHOD** -> gui.shared.items_parameters.shell_params.OrderedDict.clear (Runtime class dictionary)
- gui.shared.items_parameters.shell_params.OrderedDict - **DECLARES_METHOD** -> gui.shared.items_parameters.shell_params.OrderedDict.values (Runtime class dictionary)
- gui.shared.items_parameters.shell_params.OrderedDict - **DECLARES_METHOD** -> gui.shared.items_parameters.shell_params.OrderedDict.itervalues (Runtime class dictionary)
- gui.shared.items_parameters.shell_params.VehicleMechanicKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.shell_params.ShellParams - **INHERITS** -> gui.shared.items_parameters.base_params.CompatibleParams (Runtime class __bases__)
- gui.shared.items_parameters.shell_params.ShellParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.shell_params.ShellParams.stunMaxDuration (Runtime property descriptor)
- gui.shared.items_parameters.shell_params.ShellParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.shell_params.ShellParams.caliber (Runtime property descriptor)
- gui.shared.items_parameters.shell_params.ShellParams - **DECLARES_METHOD** -> gui.shared.items_parameters.shell_params.ShellParams._getCompatible (Runtime class dictionary)
- gui.shared.items_parameters.shell_params.ShellParams - **DECLARES_METHOD** -> gui.shared.items_parameters.shell_params.ShellParams._ShellParams__getShellDescriptor (Runtime class dictionary)
- gui.shared.items_parameters.shell_params.ShellParams - **DECLARES_METHOD** -> gui.shared.items_parameters.shell_params.ShellParams.getParamsDict (Runtime class dictionary)
- gui.shared.items_parameters.shell_params.ShellParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.shell_params.ShellParams.normalizationAngle (Runtime property descriptor)
- gui.shared.items_parameters.shell_params.ShellParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.shell_params.ShellParams.penetrationLoss (Runtime property descriptor)
- gui.shared.items_parameters.shell_params.ShellParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.shell_params.ShellParams.piercingPower (Runtime property descriptor)
- gui.shared.items_parameters.shell_params.ShellParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.shell_params.ShellParams.explosionRadius (Runtime property descriptor)
- gui.shared.items_parameters.shell_params.ShellParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.shell_params.ShellParams.avgDamagePerSecond (Runtime property descriptor)
- gui.shared.items_parameters.shell_params.ShellParams - **DECLARES_METHOD** -> gui.shared.items_parameters.shell_params.ShellParams._extractRawParams (Runtime class dictionary)
- gui.shared.items_parameters.shell_params.ShellParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.shell_params.ShellParams.ricochetAngle (Runtime property descriptor)
- gui.shared.items_parameters.shell_params.ShellParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.shell_params.ShellParams.compatibles (Runtime property descriptor)
- gui.shared.items_parameters.shell_params.ShellParams - **DECLARES_METHOD** -> gui.shared.items_parameters.shell_params.ShellParams._ShellParams__isModernHE (Runtime class dictionary)
- gui.shared.items_parameters.shell_params.ShellParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.shell_params.ShellParams.shotSpeed (Runtime property descriptor)
- gui.shared.items_parameters.shell_params.ShellParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.shell_params.ShellParams.criticalHitChance (Runtime property descriptor)
- gui.shared.items_parameters.shell_params.ShellParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.shell_params.ShellParams.isBasic (Runtime property descriptor)
- gui.shared.items_parameters.shell_params.ShellParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.shell_params.ShellParams.screensArmorMultiplier (Runtime property descriptor)
- gui.shared.items_parameters.shell_params.ShellParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.shell_params.ShellParams.stunDurationList (Runtime property descriptor)
- gui.shared.items_parameters.shell_params.ShellParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.shell_params.ShellParams.stunMinDuration (Runtime property descriptor)
- gui.shared.items_parameters.shell_params.ShellParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.shell_params.ShellParams.damage (Runtime property descriptor)
- gui.shared.items_parameters.shell_params.ShellParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.shell_params.ShellParams.piercingPowerTable (Runtime property descriptor)
- gui.shared.items_parameters.shell_params.ShellParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.shell_params.ShellParams.maxShotDistance (Runtime property descriptor)
- gui.shared.items_parameters.shell_params.ShellParams - **DECLARES_METHOD** -> gui.shared.items_parameters.shell_params.ShellParams._ShellParams__getShellType (Runtime class dictionary)
- gui.shared.items_parameters.shell_params.ShellParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.shell_params.ShellParams.avgPiercingPower (Runtime property descriptor)
- gui.shared.items_parameters.shell_params.ShellParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.shell_params.ShellParams.avgDamage (Runtime property descriptor)
- gui.shared.items_parameters.shell_params.ShellParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.shell_params.ShellParams.avgMutableDamage (Runtime property descriptor)
- gui.shared.items_parameters.shell_params.ParamsDictProxy - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.shell_params.ParamsDictProxy - **DECLARES_METHOD** -> gui.shared.items_parameters.shell_params.ParamsDictProxy.keys (Runtime class dictionary)
- gui.shared.items_parameters.shell_params.ParamsDictProxy - **DECLARES_METHOD** -> gui.shared.items_parameters.shell_params.ParamsDictProxy.items (Runtime class dictionary)
- gui.shared.items_parameters.shell_params.ParamsDictProxy - **DECLARES_METHOD** -> gui.shared.items_parameters.shell_params.ParamsDictProxy.get (Runtime class dictionary)
- gui.shared.items_parameters.shell_params.ParamsDictProxy - **DECLARES_METHOD** -> gui.shared.items_parameters.shell_params.ParamsDictProxy._ParamsDictProxy__checkConditions (Runtime class dictionary)
- gui.shared.items_parameters.shell_params.ParamsDictProxy - **DECLARES_METHOD** -> gui.shared.items_parameters.shell_params.ParamsDictProxy.pop (Runtime class dictionary)
- gui.shared.items_parameters.shell_params.ParamsDictProxy - **DECLARES_METHOD** -> gui.shared.items_parameters.shell_params.ParamsDictProxy.values (Runtime class dictionary)
- gui.shared.items_parameters.shell_params.ParamsDictProxy - **DECLARES_METHOD** -> gui.shared.items_parameters.shell_params.ParamsDictProxy.iteritems (Runtime class dictionary)
- gui.shared.items_parameters.shell_params.ParamsDictProxy - **DECLARES_METHOD** -> gui.shared.items_parameters.shell_params.ParamsDictProxy._ParamsDictProxy__loadAllValues (Runtime class dictionary)
- gui.shared.items_parameters.shell_params.IntEnum - **INHERITS** -> __builtin__.int (Runtime class __bases__)
- gui.shared.items_parameters.shell_params.IntEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.shared.items_parameters.shell_params.IntEnum - **DECLARES_METHOD** -> gui.shared.items_parameters.shell_params.IntEnum._member_type_ (Runtime class dictionary)
- gui.shared.items_parameters.shell_params - **IMPORTS** -> math (Runtime module namespace reference)
- gui.shared.items_parameters.shell_params - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.shared.items_parameters.shell_params.CompatibleParams - **INHERITS** -> gui.shared.items_parameters.base_params.ParameterBase (Runtime class __bases__)
- gui.shared.items_parameters.shell_params.CompatibleParams - **DECLARES_METHOD** -> gui.shared.items_parameters.shell_params.CompatibleParams._getCompatible (Runtime class dictionary)
- gui.shared.items_parameters.shell_params.CompatibleParams - **DECLARES_PROPERTY** -> gui.shared.items_parameters.shell_params.CompatibleParams.compatibles (Runtime property descriptor)
- gui.shared.items_parameters.shell_params.CriticalHitChanceType - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.shared.items_parameters.shell_params.CriticalHitChanceType - **DECLARES_METHOD** -> gui.shared.items_parameters.shell_params.CriticalHitChanceType._member_type_ (Runtime class dictionary)
- gui.shared.items_parameters.shell_params.SHELL_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.shell_params - **IMPORTS** -> items.vehicles (Runtime module namespace reference)