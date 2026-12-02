# comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings
- **Objects:** 23
- **Updated:** 2026-12-02 10:58:14

## Objects

### comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/impl/lobby/battle_results/comp7_team_stats_params_settings.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "BattleResults", 
    "COMP7_PARAMETERS_UPDATE", 
    "Comp7ParamType", 
    "EntityCaptured", 
    "R", 
    "RegularParamType", 
    "ValueType", 
    "_Parameter", 
    "absolute_import", 
    "getPoiCapturable", 
    "getStatsParamValue", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings.BattleResults

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings.Comp7ParamType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "ARTILLERYSTRIKE", 
    "CAPTUREDPOINTSOFINTEREST", 
    "CAPTUREPOINTSVAL", 
    "DAMAGEASSISTED", 
    "DAMAGEASSISTEDSELF", 
    "DAMAGEASSISTEDSTUN", 
    "DAMAGEASSISTEDSTUNSELF", 
    "DAMAGEBLOCKEDBYARMOR", 
    "DAMAGEDEALT", 
    "DAMAGEDEALTBYSKILLS", 
    "DAMAGEDKILLED", 
    "DIRECTHITSRECEIVED", 
    "EXPLOSIONHITS", 
    "EXPLOSIONHITSRECEIVED", 
    "HEALED", 
    "HITS", 
    "MILEAGE", 
    "NODAMAGEDIRECTHITSRECEIVED", 
    "PIERCINGSRECEIVED", 
    "ROLESKILLUSED", 
    "SHOTS", 
    "SNIPERDAMAGEDEALT", 
    "SPOTTED", 
    "STUNDURATION", 
    "STUNNUM", 
    "TEAMHITSDAMAGE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings.Comp7ParamType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings.Comp7ParamType"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings.EntityCaptured

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "POI_CAPTURABLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings.R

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

**Additional Topics:** XML and Game Configuration, Resources and Configuration

### comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings.RegularParamType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "ARTILLERYSTRIKE", 
    "CAPTUREPOINTSVAL", 
    "DAMAGEASSISTED", 
    "DAMAGEASSISTEDSELF", 
    "DAMAGEASSISTEDSTUN", 
    "DAMAGEASSISTEDSTUNSELF", 
    "DAMAGEBLOCKEDBYARMOR", 
    "DAMAGEDEALT", 
    "DAMAGEDKILLED", 
    "DIRECTHITSRECEIVED", 
    "EXPLOSIONHITS", 
    "EXPLOSIONHITSRECEIVED", 
    "HITS", 
    "MILEAGE", 
    "NODAMAGEDIRECTHITSRECEIVED", 
    "PIERCINGSRECEIVED", 
    "SHOTS", 
    "SNIPERDAMAGEDEALT", 
    "SPOTTED", 
    "STUNDURATION", 
    "STUNNUM", 
    "TEAMHITSDAMAGE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings.RegularParamType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings.RegularParamType"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings.ValueType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "FLOAT", 
    "INTEGER", 
    "TIME", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings.ValueType._member_type_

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
  "owner_class": "comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings.ValueType"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Resources and Configuration

### comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_Parameter(path, stringId, fields, valueType, conditions, extractor, details)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "conditions", 
    "details", 
    "extractor", 
    "fields", 
    "path", 
    "stringId", 
    "valueType"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _Parameter object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _Parameter object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter.conditions

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter.details

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter.extractor

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter.fields

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter.path

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter.stringId

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter.valueType

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings.getPoiCapturable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (summarizeInfo, fields, _)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings.getStatsParamValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (summarizeInfo, fields, _)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

## Relationships

- comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings.RegularParamType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings.RegularParamType - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings.RegularParamType._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings.EntityCaptured - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter.extractor (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter._make (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter.valueType (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter._replace (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter._asdict (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter.path (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter.fields (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter.stringId (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter.conditions (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings._Parameter.details (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings - **IMPORTS** -> typing (Runtime module namespace reference)
- comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings.BattleResults - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings.Comp7ParamType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings.Comp7ParamType - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings.Comp7ParamType._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings.ValueType - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings.ValueType - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.comp7_team_stats_params_settings.ValueType._member_type_ (Runtime class dictionary)