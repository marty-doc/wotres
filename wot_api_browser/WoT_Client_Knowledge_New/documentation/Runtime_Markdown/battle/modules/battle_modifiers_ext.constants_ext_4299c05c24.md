# battle_modifiers_ext.constants_ext

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/battle_modifiers_ext.constants_ext
- **Objects:** 54
- **Updated:** 2026-12-02 10:57:30

## Objects

### battle_modifiers_ext.constants_ext

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_modifiers/scripts/common/battle_modifiers_ext/constants_ext.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "BATTLE_LOG_SHELL_TYPES", 
    "BATTLE_MODIFIERS_DIR", 
    "BATTLE_MODIFIERS_XML", 
    "BATTLE_PARAMS_XML_PATH", 
    "Caliber", 
    "ClientDomain", 
    "DEBUG_MODIFIERS", 
    "DataType", 
    "ERROR_TEMPLATE", 
    "FAKE_PARAM_NAME", 
    "GameplayImpact", 
    "GunCaliber", 
    "IS_DEVELOPMENT", 
    "MAX_CONSTANTS_CACHE_LAYER_COUNT", 
    "MAX_VEHICLE_CACHE_LAYER_COUNT", 
    "ModifierDomain", 
    "ModifierRestriction", 
    "ModifiersWithRemapping", 
    "NodeType", 
    "OrderedDict", 
    "PhysicalType", 
    "REMAPPING_XML_PATH", 
    "RemappingConditionNames", 
    "RemappingNames", 
    "SHELL_TYPES", 
    "ShellCaliber", 
    "ShellKind", 
    "USE_CONSTANTS_CACHE", 
    "USE_VEHICLE_CACHE", 
    "UseType", 
    "absolute_import", 
    "iteritems", 
    "typing", 
    "viewitems", 
    "viewvalues"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.constants_ext.BATTLE_LOG_SHELL_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "ARMOR_PIERCING", 
    "ARMOR_PIERCING_CR", 
    "ARMOR_PIERCING_HE", 
    "HE_LEGACY_NO_STUN", 
    "HE_LEGACY_STUN", 
    "HE_MODERN", 
    "HOLLOW_CHARGE", 
    "SMOKE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getIndex", 
    "getShellType", 
    "getType"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### battle_modifiers_ext.constants_ext.BATTLE_LOG_SHELL_TYPES._member_type_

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
  "owner_class": "battle_modifiers_ext.constants_ext.BATTLE_LOG_SHELL_TYPES"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Localization and Text

### battle_modifiers_ext.constants_ext.BATTLE_LOG_SHELL_TYPES.getIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, shellDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.constants_ext.BATTLE_LOG_SHELL_TYPES"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### battle_modifiers_ext.constants_ext.BATTLE_LOG_SHELL_TYPES.getShellType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.constants_ext.BATTLE_LOG_SHELL_TYPES"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### battle_modifiers_ext.constants_ext.BATTLE_LOG_SHELL_TYPES.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, shellDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.constants_ext.BATTLE_LOG_SHELL_TYPES"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### battle_modifiers_ext.constants_ext.BATTLE_MODIFIERS_DIR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

scripts/server_xml/battle_modifiers/

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.constants_ext.BATTLE_MODIFIERS_XML

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

battle_modifiers.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.constants_ext.BATTLE_PARAMS_XML_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

scripts/item_defs/battle_params.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, File System and Packages

### battle_modifiers_ext.constants_ext.Caliber

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "AUTO", 
    "HUGE", 
    "LARGE", 
    "MAIN", 
    "MEDIUM", 
    "NAME_TO_CALIBER", 
    "SMALL", 
    "get"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.constants_ext.Caliber.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, targetCaliber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.constants_ext.Caliber"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.constants_ext.ClientDomain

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

### battle_modifiers_ext.constants_ext.DEBUG_MODIFIERS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### battle_modifiers_ext.constants_ext.DataType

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

### battle_modifiers_ext.constants_ext.ERROR_TEMPLATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

[BattleModifiers] {} for param {}

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.constants_ext.FAKE_PARAM_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

fakeParam

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.constants_ext.GameplayImpact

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

### battle_modifiers_ext.constants_ext.GunCaliber

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "NAME_TO_CALIBER"
  ], 
  "bases": [
    "battle_modifiers_ext.constants_ext.Caliber"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.constants_ext.IS_DEVELOPMENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.constants_ext.MAX_CONSTANTS_CACHE_LAYER_COUNT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.constants_ext.MAX_VEHICLE_CACHE_LAYER_COUNT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battle_modifiers_ext.constants_ext.ModifierDomain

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

### battle_modifiers_ext.constants_ext.ModifierRestriction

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

### battle_modifiers_ext.constants_ext.ModifiersWithRemapping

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

### battle_modifiers_ext.constants_ext.NodeType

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

### battle_modifiers_ext.constants_ext.OrderedDict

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

### battle_modifiers_ext.constants_ext.OrderedDict.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.constants_ext.OrderedDict"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.constants_ext.OrderedDict.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.constants_ext.OrderedDict"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.constants_ext.OrderedDict.fromkeys

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.constants_ext.OrderedDict"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.constants_ext.OrderedDict.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.constants_ext.OrderedDict"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.constants_ext.OrderedDict.iteritems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.constants_ext.OrderedDict"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.constants_ext.OrderedDict.iterkeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.constants_ext.OrderedDict"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.constants_ext.OrderedDict.itervalues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.constants_ext.OrderedDict"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.constants_ext.OrderedDict.keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.constants_ext.OrderedDict"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.constants_ext.OrderedDict.move_to_end

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.constants_ext.OrderedDict"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.constants_ext.OrderedDict.pop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.constants_ext.OrderedDict"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.constants_ext.OrderedDict.popitem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.constants_ext.OrderedDict"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.constants_ext.OrderedDict.setdefault

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.constants_ext.OrderedDict"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.constants_ext.OrderedDict.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.constants_ext.OrderedDict"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.constants_ext.OrderedDict.values

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.constants_ext.OrderedDict"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.constants_ext.PhysicalType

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

### battle_modifiers_ext.constants_ext.REMAPPING_XML_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

scripts/item_defs/remapping.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, File System and Packages

### battle_modifiers_ext.constants_ext.RemappingConditionNames

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ALL", 
    "GUN_CALIBER", 
    "GUN_NAME", 
    "NATION", 
    "OUTFIT", 
    "REMAPPING_NAME", 
    "SHELL_CALIBER", 
    "SHELL_KIND", 
    "SHELL_SHOTS_COUNT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.constants_ext.RemappingNames

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "FEP_FALL_TANKS", 
    "TEST"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.constants_ext.SHELL_TYPES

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

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### battle_modifiers_ext.constants_ext.ShellCaliber

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "NAME_TO_CALIBER"
  ], 
  "bases": [
    "battle_modifiers_ext.constants_ext.Caliber"
  ]
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### battle_modifiers_ext.constants_ext.ShellKind

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ALL_IMPROVED", 
    "ALL_KEY", 
    "ALL_REGULAR", 
    "IMPROVED_POSTFIX", 
    "get"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### battle_modifiers_ext.constants_ext.ShellKind.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_modifiers_ext.constants_ext.ShellKind"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables

### battle_modifiers_ext.constants_ext.USE_CONSTANTS_CACHE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.constants_ext.USE_VEHICLE_CACHE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### battle_modifiers_ext.constants_ext.UseType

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

### battle_modifiers_ext.constants_ext.iteritems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### battle_modifiers_ext.constants_ext.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### battle_modifiers_ext.constants_ext.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- battle_modifiers_ext.constants_ext.GunCaliber - **INHERITS** -> battle_modifiers_ext.constants_ext.Caliber (Runtime class __bases__)
- battle_modifiers_ext.constants_ext.OrderedDict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- battle_modifiers_ext.constants_ext.OrderedDict - **INHERITS** -> _abcoll.MutableMapping (Runtime class __bases__)
- battle_modifiers_ext.constants_ext.OrderedDict - **DECLARES_METHOD** -> battle_modifiers_ext.constants_ext.OrderedDict.keys (Runtime class dictionary)
- battle_modifiers_ext.constants_ext.OrderedDict - **DECLARES_METHOD** -> battle_modifiers_ext.constants_ext.OrderedDict.iteritems (Runtime class dictionary)
- battle_modifiers_ext.constants_ext.OrderedDict - **DECLARES_METHOD** -> battle_modifiers_ext.constants_ext.OrderedDict.update (Runtime class dictionary)
- battle_modifiers_ext.constants_ext.OrderedDict - **DECLARES_METHOD** -> battle_modifiers_ext.constants_ext.OrderedDict.pop (Runtime class dictionary)
- battle_modifiers_ext.constants_ext.OrderedDict - **DECLARES_METHOD** -> battle_modifiers_ext.constants_ext.OrderedDict.move_to_end (Runtime class dictionary)
- battle_modifiers_ext.constants_ext.OrderedDict - **DECLARES_METHOD** -> battle_modifiers_ext.constants_ext.OrderedDict.popitem (Runtime class dictionary)
- battle_modifiers_ext.constants_ext.OrderedDict - **DECLARES_METHOD** -> battle_modifiers_ext.constants_ext.OrderedDict.copy (Runtime class dictionary)
- battle_modifiers_ext.constants_ext.OrderedDict - **DECLARES_METHOD** -> battle_modifiers_ext.constants_ext.OrderedDict.iterkeys (Runtime class dictionary)
- battle_modifiers_ext.constants_ext.OrderedDict - **DECLARES_METHOD** -> battle_modifiers_ext.constants_ext.OrderedDict.fromkeys (Runtime class dictionary)
- battle_modifiers_ext.constants_ext.OrderedDict - **DECLARES_METHOD** -> battle_modifiers_ext.constants_ext.OrderedDict.setdefault (Runtime class dictionary)
- battle_modifiers_ext.constants_ext.OrderedDict - **DECLARES_METHOD** -> battle_modifiers_ext.constants_ext.OrderedDict.items (Runtime class dictionary)
- battle_modifiers_ext.constants_ext.OrderedDict - **DECLARES_METHOD** -> battle_modifiers_ext.constants_ext.OrderedDict.clear (Runtime class dictionary)
- battle_modifiers_ext.constants_ext.OrderedDict - **DECLARES_METHOD** -> battle_modifiers_ext.constants_ext.OrderedDict.values (Runtime class dictionary)
- battle_modifiers_ext.constants_ext.OrderedDict - **DECLARES_METHOD** -> battle_modifiers_ext.constants_ext.OrderedDict.itervalues (Runtime class dictionary)
- battle_modifiers_ext.constants_ext.RemappingConditionNames - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.constants_ext.RemappingNames - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.constants_ext.Caliber - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.constants_ext.Caliber - **DECLARES_METHOD** -> battle_modifiers_ext.constants_ext.Caliber.get (Runtime class dictionary)
- battle_modifiers_ext.constants_ext.PhysicalType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.constants_ext.GameplayImpact - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.constants_ext.ModifierDomain - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.constants_ext.BATTLE_LOG_SHELL_TYPES - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- battle_modifiers_ext.constants_ext.BATTLE_LOG_SHELL_TYPES - **DECLARES_METHOD** -> battle_modifiers_ext.constants_ext.BATTLE_LOG_SHELL_TYPES.getShellType (Runtime class dictionary)
- battle_modifiers_ext.constants_ext.BATTLE_LOG_SHELL_TYPES - **DECLARES_METHOD** -> battle_modifiers_ext.constants_ext.BATTLE_LOG_SHELL_TYPES.getType (Runtime class dictionary)
- battle_modifiers_ext.constants_ext.BATTLE_LOG_SHELL_TYPES - **DECLARES_METHOD** -> battle_modifiers_ext.constants_ext.BATTLE_LOG_SHELL_TYPES.getIndex (Runtime class dictionary)
- battle_modifiers_ext.constants_ext.BATTLE_LOG_SHELL_TYPES - **DECLARES_METHOD** -> battle_modifiers_ext.constants_ext.BATTLE_LOG_SHELL_TYPES._member_type_ (Runtime class dictionary)
- battle_modifiers_ext.constants_ext.ClientDomain - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.constants_ext.ModifiersWithRemapping - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.constants_ext.NodeType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.constants_ext.SHELL_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.constants_ext.DataType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.constants_ext.UseType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.constants_ext - **IMPORTS** -> typing (Runtime module namespace reference)
- battle_modifiers_ext.constants_ext.ModifierRestriction - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.constants_ext.ShellCaliber - **INHERITS** -> battle_modifiers_ext.constants_ext.Caliber (Runtime class __bases__)
- battle_modifiers_ext.constants_ext.ShellKind - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.constants_ext.ShellKind - **DECLARES_METHOD** -> battle_modifiers_ext.constants_ext.ShellKind.get (Runtime class dictionary)