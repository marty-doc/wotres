# serialization.component_bin_serializer

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/serialization.component_bin_serializer
- **Objects:** 13
- **Updated:** 2026-12-02 11:22:42

## Objects

### serialization.component_bin_serializer

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/serialization/component_bin_serializer.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ComponentBinSerializer", 
    "FieldFlags", 
    "FieldTypes", 
    "IS_EDITOR", 
    "SerializationException", 
    "absolute_import", 
    "iteritems", 
    "varint"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.component_bin_serializer.ComponentBinSerializer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_ComponentBinSerializer__serialize", 
    "_ComponentBinSerializer__serializeArray", 
    "_ComponentBinSerializer__serializeCustomType", 
    "_ComponentBinSerializer__serializeString", 
    "serialize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.component_bin_serializer.ComponentBinSerializer._ComponentBinSerializer__serialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, itemType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.component_bin_serializer.ComponentBinSerializer"
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.component_bin_serializer.ComponentBinSerializer._ComponentBinSerializer__serializeArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, itemType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.component_bin_serializer.ComponentBinSerializer"
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.component_bin_serializer.ComponentBinSerializer._ComponentBinSerializer__serializeCustomType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, obj)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.component_bin_serializer.ComponentBinSerializer"
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.component_bin_serializer.ComponentBinSerializer._ComponentBinSerializer__serializeString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.component_bin_serializer.ComponentBinSerializer"
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.component_bin_serializer.ComponentBinSerializer.serialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, target)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.component_bin_serializer.ComponentBinSerializer"
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.component_bin_serializer.FieldFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "DEPRECATED", 
    "NONE", 
    "NON_BIN", 
    "NON_SERIALIZABLE", 
    "NON_XML", 
    "SAVE_AS_EDITOR_ONLY", 
    "SAVE_AS_STRING", 
    "WEAK_EQUAL_IGNORED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.component_bin_serializer.FieldFlags._member_type_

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
  "owner_class": "serialization.component_bin_serializer.FieldFlags"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### serialization.component_bin_serializer.FieldTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "APPLY_AREA_ENUM", 
    "CUSTOM_TYPE_OFFSET", 
    "FLOAT", 
    "OPTIONS_ENUM", 
    "STRING", 
    "TAGS", 
    "TYPED_ARRAY", 
    "VARINT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.component_bin_serializer.IS_EDITOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.component_bin_serializer.SerializationException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### serialization.component_bin_serializer.iteritems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- serialization.component_bin_serializer - **IMPORTS** -> varint (Runtime module namespace reference)
- serialization.component_bin_serializer.ComponentBinSerializer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- serialization.component_bin_serializer.ComponentBinSerializer - **DECLARES_METHOD** -> serialization.component_bin_serializer.ComponentBinSerializer.serialize (Runtime class dictionary)
- serialization.component_bin_serializer.ComponentBinSerializer - **DECLARES_METHOD** -> serialization.component_bin_serializer.ComponentBinSerializer._ComponentBinSerializer__serializeString (Runtime class dictionary)
- serialization.component_bin_serializer.ComponentBinSerializer - **DECLARES_METHOD** -> serialization.component_bin_serializer.ComponentBinSerializer._ComponentBinSerializer__serializeCustomType (Runtime class dictionary)
- serialization.component_bin_serializer.ComponentBinSerializer - **DECLARES_METHOD** -> serialization.component_bin_serializer.ComponentBinSerializer._ComponentBinSerializer__serializeArray (Runtime class dictionary)
- serialization.component_bin_serializer.ComponentBinSerializer - **DECLARES_METHOD** -> serialization.component_bin_serializer.ComponentBinSerializer._ComponentBinSerializer__serialize (Runtime class dictionary)
- serialization.component_bin_serializer.SerializationException - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- serialization.component_bin_serializer.FieldTypes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- serialization.component_bin_serializer.FieldFlags - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- serialization.component_bin_serializer.FieldFlags - **DECLARES_METHOD** -> serialization.component_bin_serializer.FieldFlags._member_type_ (Runtime class dictionary)