# gui.impl.lobby.hangar.sub_views.veh_param_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.hangar.sub_views.veh_param_helpers
- **Objects:** 36
- **Updated:** 2026-12-02 11:12:23

## Objects

### gui.impl.lobby.hangar.sub_views.veh_param_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/hangar/sub_views/veh_param_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "BuffIconType", 
    "FORMAT_SETTINGS", 
    "HighlightType", 
    "KPI", 
    "KPI_FORMATTERS", 
    "MAX_RELATIVE_VALUE", 
    "PARAM_STATE", 
    "SMART_ROUND_PARAMS", 
    "_EQUAL_TO_ZERO_LITERAL", 
    "_NUMBER_DIGITS", 
    "_STATE_COLOR_MAP", 
    "_applyFormat", 
    "_cutDigits", 
    "_mapStateToHighlight", 
    "absolute_import", 
    "backport", 
    "basestring", 
    "colorize", 
    "formatAdditionalParameter", 
    "formatParameterValue", 
    "getGroupIcon", 
    "getMaxValue", 
    "hasGroupPenalties", 
    "hasNegativeEffect", 
    "hasPositiveEffect", 
    "json", 
    "kpiFormatValue", 
    "round"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.sub_views.veh_param_helpers.BuffIconType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "DECREASE", 
    "INCREASE", 
    "MIXED", 
    "NONE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.sub_views.veh_param_helpers.BuffIconType._member_type_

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
  "owner_class": "gui.impl.lobby.hangar.sub_views.veh_param_helpers.BuffIconType"
}

**Additional Topics:** User Interface, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.sub_views.veh_param_helpers.HighlightType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "DECREASE", 
    "INCREASE", 
    "NONE", 
    "SITUATIONAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.sub_views.veh_param_helpers.HighlightType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.sub_views.veh_param_helpers.HighlightType"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "Name", 
    "Type", 
    "_KPI__isDebuff", 
    "_KPI__isSituational", 
    "_KPI__name", 
    "_KPI__specValue", 
    "_KPI__type", 
    "_KPI__value", 
    "_KPI__vehicleTypes", 
    "getDescriptionR", 
    "getLongDescriptionR", 
    "isDebuff", 
    "isPositive", 
    "name", 
    "situational", 
    "specValue", 
    "type", 
    "value", 
    "vehicleTypes"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI.Name

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI.Type

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI.getDescriptionR

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI.getLongDescriptionR

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI.isDebuff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI.isPositive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI.situational

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI.specValue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI.type

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI.value

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI.vehicleTypes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.sub_views.veh_param_helpers.MAX_RELATIVE_VALUE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1000

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.sub_views.veh_param_helpers.PARAM_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "BETTER", 
    "NORMAL", 
    "NOT_APPLICABLE", 
    "SITUATIONAL", 
    "WORSE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.sub_views.veh_param_helpers._EQUAL_TO_ZERO_LITERAL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

~0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.sub_views.veh_param_helpers._NUMBER_DIGITS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.sub_views.veh_param_helpers._applyFormat

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.sub_views.veh_param_helpers._cutDigits

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.sub_views.veh_param_helpers._mapStateToHighlight

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (state)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.sub_views.veh_param_helpers.basestring

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Type basestring cannot be instantiated; it is the base for str and unicode.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.sub_views.veh_param_helpers.colorize

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (paramStr, state)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.sub_views.veh_param_helpers.formatAdditionalParameter

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.sub_views.veh_param_helpers.formatParameterValue

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.sub_views.veh_param_helpers.getGroupIcon

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (parameter, comparator)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.sub_views.veh_param_helpers.getMaxValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value, delta)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.sub_views.veh_param_helpers.hasGroupPenalties

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (groupName, comparator)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.sub_views.veh_param_helpers.hasNegativeEffect

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (groupName, comparator)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Visual Effects, Hangar and Garage

### gui.impl.lobby.hangar.sub_views.veh_param_helpers.hasPositiveEffect

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (groupName, comparator)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Visual Effects, Hangar and Garage

### gui.impl.lobby.hangar.sub_views.veh_param_helpers.kpiFormatValue

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.sub_views.veh_param_helpers.round

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage

## Relationships

- gui.impl.lobby.hangar.sub_views.veh_param_helpers.HighlightType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.hangar.sub_views.veh_param_helpers.HighlightType - **DECLARES_METHOD** -> gui.impl.lobby.hangar.sub_views.veh_param_helpers.HighlightType._member_type_ (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.veh_param_helpers - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.hangar.sub_views.veh_param_helpers.PARAM_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.sub_views.veh_param_helpers.BuffIconType - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.hangar.sub_views.veh_param_helpers.BuffIconType - **DECLARES_METHOD** -> gui.impl.lobby.hangar.sub_views.veh_param_helpers.BuffIconType._member_type_ (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.veh_param_helpers.basestring - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.sub_views.veh_param_helpers - **IMPORTS** -> json (Runtime module namespace reference)
- gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI.name (Runtime property descriptor)
- gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI.vehicleTypes (Runtime property descriptor)
- gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI.type (Runtime property descriptor)
- gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI - **DECLARES_METHOD** -> gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI.getLongDescriptionR (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI.value (Runtime property descriptor)
- gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI.specValue (Runtime property descriptor)
- gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI.isDebuff (Runtime property descriptor)
- gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI.isPositive (Runtime property descriptor)
- gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI.situational (Runtime property descriptor)
- gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI - **DECLARES_METHOD** -> gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI.getDescriptionR (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI - **DECLARES_METHOD** -> gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI.Type (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI - **DECLARES_METHOD** -> gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI.Name (Runtime class dictionary)