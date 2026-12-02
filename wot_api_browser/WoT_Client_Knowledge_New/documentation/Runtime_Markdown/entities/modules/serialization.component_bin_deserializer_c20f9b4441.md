# serialization.component_bin_deserializer

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/serialization.component_bin_deserializer
- **Objects:** 27
- **Updated:** 2026-12-02 11:22:42

## Objects

### serialization.component_bin_deserializer

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/serialization/component_bin_deserializer.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "ComponentBinDeserializer", 
    "Dict", 
    "FastBytesIO", 
    "FieldFlags", 
    "FieldTypes", 
    "FoundItemException", 
    "IS_EDITOR", 
    "SerializableComponent", 
    "SerializationException", 
    "Type", 
    "absolute_import", 
    "iteritems", 
    "varint", 
    "xrange"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.component_bin_deserializer.ComponentBinDeserializer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_ComponentBinDeserializer__decodeArray", 
    "_ComponentBinDeserializer__decodeCustomType", 
    "_ComponentBinDeserializer__decodeString", 
    "decode", 
    "hasItem"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.component_bin_deserializer.ComponentBinDeserializer._ComponentBinDeserializer__decodeArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemType, k, path, next, wanted)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.component_bin_deserializer.ComponentBinDeserializer"
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.component_bin_deserializer.ComponentBinDeserializer._ComponentBinDeserializer__decodeCustomType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.component_bin_deserializer.ComponentBinDeserializer"
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.component_bin_deserializer.ComponentBinDeserializer._ComponentBinDeserializer__decodeString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.component_bin_deserializer.ComponentBinDeserializer"
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.component_bin_deserializer.ComponentBinDeserializer.decode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.component_bin_deserializer.ComponentBinDeserializer"
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.component_bin_deserializer.ComponentBinDeserializer.hasItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data, path, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.component_bin_deserializer.ComponentBinDeserializer"
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.component_bin_deserializer.Dict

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

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.component_bin_deserializer.Dict._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.component_bin_deserializer.Dict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.component_bin_deserializer.FastBytesIO

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

StringIO([s]) -- Return a StringIO-like stream for reading or writing

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.component_bin_deserializer.FieldFlags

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

### serialization.component_bin_deserializer.FieldFlags._member_type_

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
  "owner_class": "serialization.component_bin_deserializer.FieldFlags"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### serialization.component_bin_deserializer.FieldTypes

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

### serialization.component_bin_deserializer.FoundItemException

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

### serialization.component_bin_deserializer.IS_EDITOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.component_bin_deserializer.SerializableComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_SerializableComponent__eq", 
    "_SerializableComponent__writeStr", 
    "copy", 
    "customType", 
    "fields", 
    "isFilled", 
    "preview", 
    "to_dict", 
    "weak_eq"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.component_bin_deserializer.SerializableComponent._SerializableComponent__eq

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other, ignoreFlags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.component_bin_deserializer.SerializableComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.component_bin_deserializer.SerializableComponent._SerializableComponent__writeStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stream)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.component_bin_deserializer.SerializableComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.component_bin_deserializer.SerializableComponent.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.component_bin_deserializer.SerializableComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.component_bin_deserializer.SerializableComponent.isFilled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.component_bin_deserializer.SerializableComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.component_bin_deserializer.SerializableComponent.to_dict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.component_bin_deserializer.SerializableComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.component_bin_deserializer.SerializableComponent.weak_eq

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.component_bin_deserializer.SerializableComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.component_bin_deserializer.SerializationException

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

### serialization.component_bin_deserializer.Type

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "typing.Generic"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.component_bin_deserializer.Type._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.component_bin_deserializer.Type"
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.component_bin_deserializer.iteritems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.component_bin_deserializer.xrange

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

xrange(stop) -> xrange object
xrange(start, stop[, step]) -> xrange object

Like range(), but instead of returning a list, returns an object that
generates the numbers in the range on demand.  For looping, this is 
slightly faster than range() and more memory efficient.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- serialization.component_bin_deserializer - **IMPORTS** -> varint (Runtime module namespace reference)
- serialization.component_bin_deserializer.ComponentBinDeserializer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- serialization.component_bin_deserializer.ComponentBinDeserializer - **DECLARES_METHOD** -> serialization.component_bin_deserializer.ComponentBinDeserializer.decode (Runtime class dictionary)
- serialization.component_bin_deserializer.ComponentBinDeserializer - **DECLARES_METHOD** -> serialization.component_bin_deserializer.ComponentBinDeserializer._ComponentBinDeserializer__decodeCustomType (Runtime class dictionary)
- serialization.component_bin_deserializer.ComponentBinDeserializer - **DECLARES_METHOD** -> serialization.component_bin_deserializer.ComponentBinDeserializer._ComponentBinDeserializer__decodeString (Runtime class dictionary)
- serialization.component_bin_deserializer.ComponentBinDeserializer - **DECLARES_METHOD** -> serialization.component_bin_deserializer.ComponentBinDeserializer._ComponentBinDeserializer__decodeArray (Runtime class dictionary)
- serialization.component_bin_deserializer.ComponentBinDeserializer - **DECLARES_METHOD** -> serialization.component_bin_deserializer.ComponentBinDeserializer.hasItem (Runtime class dictionary)
- serialization.component_bin_deserializer.SerializationException - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- serialization.component_bin_deserializer.xrange - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- serialization.component_bin_deserializer.FieldTypes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- serialization.component_bin_deserializer.Dict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- serialization.component_bin_deserializer.Dict - **INHERITS** -> typing.MutableMapping (Runtime class __bases__)
- serialization.component_bin_deserializer.Dict - **DECLARES_METHOD** -> serialization.component_bin_deserializer.Dict._gorg (Runtime class dictionary)
- serialization.component_bin_deserializer.FieldFlags - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- serialization.component_bin_deserializer.FieldFlags - **DECLARES_METHOD** -> serialization.component_bin_deserializer.FieldFlags._member_type_ (Runtime class dictionary)
- serialization.component_bin_deserializer.Type - **INHERITS** -> typing.Generic (Runtime class __bases__)
- serialization.component_bin_deserializer.Type - **DECLARES_METHOD** -> serialization.component_bin_deserializer.Type._gorg (Runtime class dictionary)
- serialization.component_bin_deserializer.FoundItemException - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- serialization.component_bin_deserializer.SerializableComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- serialization.component_bin_deserializer.SerializableComponent - **DECLARES_METHOD** -> serialization.component_bin_deserializer.SerializableComponent.weak_eq (Runtime class dictionary)
- serialization.component_bin_deserializer.SerializableComponent - **DECLARES_METHOD** -> serialization.component_bin_deserializer.SerializableComponent.to_dict (Runtime class dictionary)
- serialization.component_bin_deserializer.SerializableComponent - **DECLARES_METHOD** -> serialization.component_bin_deserializer.SerializableComponent._SerializableComponent__writeStr (Runtime class dictionary)
- serialization.component_bin_deserializer.SerializableComponent - **DECLARES_METHOD** -> serialization.component_bin_deserializer.SerializableComponent.isFilled (Runtime class dictionary)
- serialization.component_bin_deserializer.SerializableComponent - **DECLARES_METHOD** -> serialization.component_bin_deserializer.SerializableComponent.copy (Runtime class dictionary)
- serialization.component_bin_deserializer.SerializableComponent - **DECLARES_METHOD** -> serialization.component_bin_deserializer.SerializableComponent._SerializableComponent__eq (Runtime class dictionary)