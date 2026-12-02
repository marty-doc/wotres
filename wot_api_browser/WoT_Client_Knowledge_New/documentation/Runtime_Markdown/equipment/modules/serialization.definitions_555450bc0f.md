# serialization.definitions

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/serialization.definitions
- **Objects:** 13
- **Updated:** 2026-12-02 11:22:43

## Objects

### serialization.definitions

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/serialization/definitions.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "FieldFlags", 
    "FieldType", 
    "FieldTypes", 
    "IS_EDITOR", 
    "absolute_import", 
    "enum", 
    "namedtuple"
  ]
}

**Additional Topics:** XML and Game Configuration

### serialization.definitions.FieldFlags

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

**Additional Topics:** XML and Game Configuration

### serialization.definitions.FieldFlags._member_type_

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
  "owner_class": "serialization.definitions.FieldFlags"
}

**Additional Topics:** Localization and Text, XML and Game Configuration

### serialization.definitions.FieldType

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

FieldType(type, default, flags)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "default", 
    "flags", 
    "type"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** XML and Game Configuration

### serialization.definitions.FieldType._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.definitions.FieldType"
}

**Additional Topics:** XML and Game Configuration

### serialization.definitions.FieldType._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new FieldType object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.definitions.FieldType"
}

**Additional Topics:** XML and Game Configuration

### serialization.definitions.FieldType._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new FieldType object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.definitions.FieldType"
}

**Additional Topics:** XML and Game Configuration

### serialization.definitions.FieldType.default

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "serialization.definitions.FieldType"
}

**Additional Topics:** XML and Game Configuration

### serialization.definitions.FieldType.flags

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "serialization.definitions.FieldType"
}

**Additional Topics:** XML and Game Configuration

### serialization.definitions.FieldType.type

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "serialization.definitions.FieldType"
}

**Additional Topics:** XML and Game Configuration

### serialization.definitions.FieldTypes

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

**Additional Topics:** XML and Game Configuration

### serialization.definitions.IS_EDITOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** XML and Game Configuration

### serialization.definitions.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration

## Relationships

- serialization.definitions - **IMPORTS** -> enum (Runtime module namespace reference)
- serialization.definitions.FieldTypes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- serialization.definitions.FieldFlags - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- serialization.definitions.FieldFlags - **DECLARES_METHOD** -> serialization.definitions.FieldFlags._member_type_ (Runtime class dictionary)
- serialization.definitions.FieldType - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- serialization.definitions.FieldType - **DECLARES_METHOD** -> serialization.definitions.FieldType._replace (Runtime class dictionary)
- serialization.definitions.FieldType - **DECLARES_PROPERTY** -> serialization.definitions.FieldType.default (Runtime property descriptor)
- serialization.definitions.FieldType - **DECLARES_METHOD** -> serialization.definitions.FieldType._make (Runtime class dictionary)
- serialization.definitions.FieldType - **DECLARES_METHOD** -> serialization.definitions.FieldType._asdict (Runtime class dictionary)
- serialization.definitions.FieldType - **DECLARES_PROPERTY** -> serialization.definitions.FieldType.flags (Runtime property descriptor)
- serialization.definitions.FieldType - **DECLARES_PROPERTY** -> serialization.definitions.FieldType.type (Runtime property descriptor)