# visual_script.type

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/visual_script.type
- **Objects:** 45
- **Updated:** 2026-12-02 11:23:34

## Objects

### visual_script.type

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/visual_script/type.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "ASPECT", 
    "AllowVScriptStruct", 
    "Any", 
    "EDITOR_TYPE", 
    "Enumeration", 
    "IntEnum", 
    "List", 
    "VScriptEnum", 
    "VScriptStruct", 
    "VScriptStructField", 
    "VScriptType", 
    "absolute_import", 
    "getmembers", 
    "viewitems", 
    "viewvalues", 
    "with_metaclass"
  ]
}

### visual_script.type.ASPECT

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "CLIENT", 
    "HANGAR", 
    "SERVER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.type.AllowVScriptStruct

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.type"
  ]
}

### visual_script.type.Any

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### visual_script.type.EDITOR_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "COMPLEX_KEY_SELECTOR", 
    "ENUM_SELECTOR", 
    "NONE", 
    "STR_KEY_SELECTOR", 
    "VEHICLE_NAME_SELECTOR", 
    "VEHICLE_PRESET_SELECTOR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.type.Enumeration

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

<member '__doc__' of 'Enumeration' objects>

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_Enumeration__appendEnumItem", 
    "_Enumeration__appendEnumItems", 
    "_Enumeration__idxLookup", 
    "_Enumeration__lookup", 
    "all", 
    "inject", 
    "keys", 
    "lookup", 
    "of"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.type.Enumeration._Enumeration__appendEnumItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, enumItem, instance, uniqueNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.type.Enumeration"
}

### visual_script.type.Enumeration._Enumeration__appendEnumItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enumList, instance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.type.Enumeration"
}

### visual_script.type.Enumeration.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.type.Enumeration"
}

### visual_script.type.Enumeration.inject

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.type.Enumeration"
}

### visual_script.type.Enumeration.keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.type.Enumeration"
}

### visual_script.type.Enumeration.lookup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.type.Enumeration"
}

### visual_script.type.Enumeration.of

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.type.Enumeration"
}

### visual_script.type.IntEnum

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

### visual_script.type.IntEnum._member_type_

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
  "owner_class": "visual_script.type.IntEnum"
}

**Additional Topics:** Localization and Text

### visual_script.type.List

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

### visual_script.type.List._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.type.List"
}

### visual_script.type.VScriptEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_vs_collectEnumEntries", 
    "slotType", 
    "vs_aspects", 
    "vs_enum", 
    "vs_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.type.VScriptEnum._vs_collectEnumEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.type.VScriptEnum"
}

### visual_script.type.VScriptEnum.slotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.type.VScriptEnum"
}

### visual_script.type.VScriptEnum.vs_aspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.type.VScriptEnum"
}

### visual_script.type.VScriptEnum.vs_enum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.type.VScriptEnum"
}

### visual_script.type.VScriptEnum.vs_name

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.type.VScriptEnum"
}

### visual_script.type.VScriptStruct

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "slotType", 
    "vs_aspects", 
    "vs_fields", 
    "vs_module", 
    "vs_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.type.VScriptStruct.slotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.type.VScriptStruct"
}

### visual_script.type.VScriptStruct.vs_aspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.type.VScriptStruct"
}

### visual_script.type.VScriptStruct.vs_module

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.type.VScriptStruct"
}

### visual_script.type.VScriptStruct.vs_name

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.type.VScriptStruct"
}

### visual_script.type.VScriptStructField

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.type.VScriptType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "slotType", 
    "vs_aspects", 
    "vs_connectionColor", 
    "vs_editor", 
    "vs_equals", 
    "vs_fromString", 
    "vs_iconConnected", 
    "vs_iconDisconnected", 
    "vs_name", 
    "vs_pyType", 
    "vs_toString"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.type.VScriptType.slotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.type.VScriptType"
}

### visual_script.type.VScriptType.vs_aspects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.type.VScriptType"
}

### visual_script.type.VScriptType.vs_connectionColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.type.VScriptType"
}

**Additional Topics:** Networking and Protocols

### visual_script.type.VScriptType.vs_editor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.type.VScriptType"
}

### visual_script.type.VScriptType.vs_equals

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, a, b)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.type.VScriptType"
}

### visual_script.type.VScriptType.vs_fromString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, str_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.type.VScriptType"
}

### visual_script.type.VScriptType.vs_iconConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.type.VScriptType"
}

### visual_script.type.VScriptType.vs_iconDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.type.VScriptType"
}

### visual_script.type.VScriptType.vs_name

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.type.VScriptType"
}

### visual_script.type.VScriptType.vs_pyType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.type.VScriptType"
}

### visual_script.type.VScriptType.vs_toString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "visual_script.type.VScriptType"
}

### visual_script.type.getmembers

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### visual_script.type.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### visual_script.type.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### visual_script.type.with_metaclass

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (meta, *bases)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

## Relationships

- visual_script.type.VScriptType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.type.VScriptType - **DECLARES_METHOD** -> visual_script.type.VScriptType.vs_iconConnected (Runtime class dictionary)
- visual_script.type.VScriptType - **DECLARES_METHOD** -> visual_script.type.VScriptType.vs_toString (Runtime class dictionary)
- visual_script.type.VScriptType - **DECLARES_METHOD** -> visual_script.type.VScriptType.slotType (Runtime class dictionary)
- visual_script.type.VScriptType - **DECLARES_METHOD** -> visual_script.type.VScriptType.vs_equals (Runtime class dictionary)
- visual_script.type.VScriptType - **DECLARES_METHOD** -> visual_script.type.VScriptType.vs_name (Runtime class dictionary)
- visual_script.type.VScriptType - **DECLARES_METHOD** -> visual_script.type.VScriptType.vs_aspects (Runtime class dictionary)
- visual_script.type.VScriptType - **DECLARES_METHOD** -> visual_script.type.VScriptType.vs_fromString (Runtime class dictionary)
- visual_script.type.VScriptType - **DECLARES_METHOD** -> visual_script.type.VScriptType.vs_pyType (Runtime class dictionary)
- visual_script.type.VScriptType - **DECLARES_METHOD** -> visual_script.type.VScriptType.vs_editor (Runtime class dictionary)
- visual_script.type.VScriptType - **DECLARES_METHOD** -> visual_script.type.VScriptType.vs_connectionColor (Runtime class dictionary)
- visual_script.type.VScriptType - **DECLARES_METHOD** -> visual_script.type.VScriptType.vs_iconDisconnected (Runtime class dictionary)
- visual_script.type.VScriptStructField - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.type.VScriptStruct - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.type.VScriptStruct - **DECLARES_METHOD** -> visual_script.type.VScriptStruct.vs_name (Runtime class dictionary)
- visual_script.type.VScriptStruct - **DECLARES_METHOD** -> visual_script.type.VScriptStruct.slotType (Runtime class dictionary)
- visual_script.type.VScriptStruct - **DECLARES_METHOD** -> visual_script.type.VScriptStruct.vs_aspects (Runtime class dictionary)
- visual_script.type.VScriptStruct - **DECLARES_METHOD** -> visual_script.type.VScriptStruct.vs_module (Runtime class dictionary)
- visual_script.type.VScriptEnum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.type.VScriptEnum - **DECLARES_METHOD** -> visual_script.type.VScriptEnum.slotType (Runtime class dictionary)
- visual_script.type.VScriptEnum - **DECLARES_METHOD** -> visual_script.type.VScriptEnum.vs_enum (Runtime class dictionary)
- visual_script.type.VScriptEnum - **DECLARES_METHOD** -> visual_script.type.VScriptEnum._vs_collectEnumEntries (Runtime class dictionary)
- visual_script.type.VScriptEnum - **DECLARES_METHOD** -> visual_script.type.VScriptEnum.vs_name (Runtime class dictionary)
- visual_script.type.VScriptEnum - **DECLARES_METHOD** -> visual_script.type.VScriptEnum.vs_aspects (Runtime class dictionary)
- visual_script.type.List - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- visual_script.type.List - **INHERITS** -> typing.MutableSequence (Runtime class __bases__)
- visual_script.type.List - **DECLARES_METHOD** -> visual_script.type.List._gorg (Runtime class dictionary)
- visual_script.type.Enumeration - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.type.Enumeration - **DECLARES_METHOD** -> visual_script.type.Enumeration._Enumeration__appendEnumItem (Runtime class dictionary)
- visual_script.type.Enumeration - **DECLARES_METHOD** -> visual_script.type.Enumeration._Enumeration__appendEnumItems (Runtime class dictionary)
- visual_script.type.Enumeration - **DECLARES_METHOD** -> visual_script.type.Enumeration.keys (Runtime class dictionary)
- visual_script.type.Enumeration - **DECLARES_METHOD** -> visual_script.type.Enumeration.of (Runtime class dictionary)
- visual_script.type.Enumeration - **DECLARES_METHOD** -> visual_script.type.Enumeration.all (Runtime class dictionary)
- visual_script.type.Enumeration - **DECLARES_METHOD** -> visual_script.type.Enumeration.lookup (Runtime class dictionary)
- visual_script.type.Enumeration - **DECLARES_METHOD** -> visual_script.type.Enumeration.inject (Runtime class dictionary)
- visual_script.type.IntEnum - **INHERITS** -> __builtin__.int (Runtime class __bases__)
- visual_script.type.IntEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- visual_script.type.IntEnum - **DECLARES_METHOD** -> visual_script.type.IntEnum._member_type_ (Runtime class dictionary)
- visual_script.type.EDITOR_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.type.ASPECT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- visual_script.type.AllowVScriptStruct - **INHERITS** -> __builtin__.type (Runtime class __bases__)