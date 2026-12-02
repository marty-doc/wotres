# serialization

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/serialization
- **Objects:** 53
- **Updated:** 2026-12-02 11:22:42

## Objects

### serialization

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/serialization/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "ComponentBinDeserializer", 
    "ComponentBinSerializer", 
    "ComponentXmlDeserializer", 
    "EmptyComponent", 
    "FieldFlags", 
    "FieldType", 
    "FieldTypes", 
    "FoundItemException", 
    "SerializableComponent", 
    "SerializationException", 
    "absolute_import", 
    "applyAreaEnumField", 
    "arrayField", 
    "component_bin_deserializer", 
    "component_bin_serializer", 
    "component_xml_deserializer", 
    "components", 
    "customArrayField", 
    "customFieldType", 
    "definitions", 
    "exceptions", 
    "field", 
    "intArrayField", 
    "intField", 
    "makeCompDescr", 
    "optionsEnumField", 
    "parseCompDescr", 
    "serializable_component", 
    "strField", 
    "utils", 
    "xmlOnlyApplyAreaEnumField", 
    "xmlOnlyFloatArrayField", 
    "xmlOnlyFloatField", 
    "xmlOnlyIntField", 
    "xmlOnlyTagsField"
  ]
}

### serialization.ComponentBinDeserializer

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

**Additional Topics:** Entities and Components, User Interface

### serialization.ComponentBinDeserializer._ComponentBinDeserializer__decodeArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemType, k, path, next, wanted)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.ComponentBinDeserializer"
}

**Additional Topics:** Entities and Components, User Interface

### serialization.ComponentBinDeserializer._ComponentBinDeserializer__decodeCustomType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.ComponentBinDeserializer"
}

**Additional Topics:** Entities and Components, User Interface

### serialization.ComponentBinDeserializer._ComponentBinDeserializer__decodeString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.ComponentBinDeserializer"
}

**Additional Topics:** Entities and Components, User Interface

### serialization.ComponentBinDeserializer.decode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.ComponentBinDeserializer"
}

**Additional Topics:** Entities and Components, User Interface

### serialization.ComponentBinDeserializer.hasItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data, path, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.ComponentBinDeserializer"
}

**Additional Topics:** Entities and Components, User Interface

### serialization.ComponentBinSerializer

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

**Additional Topics:** Entities and Components, User Interface

### serialization.ComponentBinSerializer._ComponentBinSerializer__serialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, itemType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.ComponentBinSerializer"
}

**Additional Topics:** Entities and Components, User Interface

### serialization.ComponentBinSerializer._ComponentBinSerializer__serializeArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, itemType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.ComponentBinSerializer"
}

**Additional Topics:** Entities and Components, User Interface

### serialization.ComponentBinSerializer._ComponentBinSerializer__serializeCustomType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, obj)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.ComponentBinSerializer"
}

**Additional Topics:** Entities and Components, User Interface

### serialization.ComponentBinSerializer._ComponentBinSerializer__serializeString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.ComponentBinSerializer"
}

**Additional Topics:** Entities and Components, User Interface

### serialization.ComponentBinSerializer.serialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, target)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.ComponentBinSerializer"
}

**Additional Topics:** Entities and Components, User Interface

### serialization.ComponentXmlDeserializer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_ComponentXmlDeserializer__decodeArray", 
    "_ComponentXmlDeserializer__decodeCustomType", 
    "_ComponentXmlDeserializer__decodeEnum", 
    "customTypes", 
    "decode"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### serialization.ComponentXmlDeserializer._ComponentXmlDeserializer__decodeArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemType, ctx, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.ComponentXmlDeserializer"
}

**Additional Topics:** Entities and Components, User Interface

### serialization.ComponentXmlDeserializer._ComponentXmlDeserializer__decodeCustomType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, customType, ctx, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.ComponentXmlDeserializer"
}

**Additional Topics:** Entities and Components, User Interface

### serialization.ComponentXmlDeserializer._ComponentXmlDeserializer__decodeEnum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, enum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.ComponentXmlDeserializer"
}

**Additional Topics:** Entities and Components, User Interface

### serialization.ComponentXmlDeserializer.decode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemType, xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.ComponentXmlDeserializer"
}

**Additional Topics:** Entities and Components, User Interface

### serialization.EmptyComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "serialization.serializable_component.SerializableComponent"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### serialization.FieldFlags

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

### serialization.FieldFlags._member_type_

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
  "owner_class": "serialization.FieldFlags"
}

**Additional Topics:** Localization and Text

### serialization.FieldType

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

### serialization.FieldType._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.FieldType"
}

### serialization.FieldType._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new FieldType object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.FieldType"
}

### serialization.FieldType._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new FieldType object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.FieldType"
}

### serialization.FieldType.default

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "serialization.FieldType"
}

### serialization.FieldType.flags

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "serialization.FieldType"
}

### serialization.FieldType.type

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "serialization.FieldType"
}

### serialization.FieldTypes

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

### serialization.FoundItemException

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

**Additional Topics:** Logging and Diagnostics

### serialization.SerializableComponent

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

**Additional Topics:** Entities and Components, User Interface

### serialization.SerializableComponent._SerializableComponent__eq

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other, ignoreFlags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.SerializableComponent"
}

**Additional Topics:** Entities and Components, User Interface

### serialization.SerializableComponent._SerializableComponent__writeStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stream)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.SerializableComponent"
}

**Additional Topics:** Entities and Components, User Interface

### serialization.SerializableComponent.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.SerializableComponent"
}

**Additional Topics:** Entities and Components, User Interface

### serialization.SerializableComponent.isFilled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.SerializableComponent"
}

**Additional Topics:** Entities and Components, User Interface

### serialization.SerializableComponent.to_dict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.SerializableComponent"
}

**Additional Topics:** Entities and Components, User Interface

### serialization.SerializableComponent.weak_eq

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.SerializableComponent"
}

**Additional Topics:** Entities and Components, User Interface

### serialization.SerializationException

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

**Additional Topics:** Logging and Diagnostics

### serialization.applyAreaEnumField

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (default=0)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### serialization.arrayField

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### serialization.customArrayField

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### serialization.customFieldType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (customType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### serialization.intArrayField

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (default=, flags=FieldFlags.NONE)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### serialization.intField

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (default=0, nonXml=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### serialization.makeCompDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (customizationItem)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### serialization.optionsEnumField

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (default=0)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### serialization.parseCompDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (CUSTOMIZATION_CLASSES, customizationElementCompDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### serialization.strField

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (default=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### serialization.xmlOnlyApplyAreaEnumField

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (default=0, flags=FieldFlags.NONE)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### serialization.xmlOnlyFloatArrayField

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (default=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### serialization.xmlOnlyFloatField

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (default=0)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### serialization.xmlOnlyIntField

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (default=0)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### serialization.xmlOnlyTagsField

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (default=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- serialization - **IMPORTS** -> serialization.component_xml_deserializer (Runtime module namespace reference)
- serialization - **IMPORTS** -> serialization.serializable_component (Runtime module namespace reference)
- serialization.FieldTypes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- serialization.FieldFlags - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- serialization.FieldFlags - **DECLARES_METHOD** -> serialization.FieldFlags._member_type_ (Runtime class dictionary)
- serialization.ComponentXmlDeserializer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- serialization.ComponentXmlDeserializer - **DECLARES_METHOD** -> serialization.ComponentXmlDeserializer.decode (Runtime class dictionary)
- serialization.ComponentXmlDeserializer - **DECLARES_METHOD** -> serialization.ComponentXmlDeserializer._ComponentXmlDeserializer__decodeCustomType (Runtime class dictionary)
- serialization.ComponentXmlDeserializer - **DECLARES_METHOD** -> serialization.ComponentXmlDeserializer._ComponentXmlDeserializer__decodeEnum (Runtime class dictionary)
- serialization.ComponentXmlDeserializer - **DECLARES_METHOD** -> serialization.ComponentXmlDeserializer._ComponentXmlDeserializer__decodeArray (Runtime class dictionary)
- serialization.EmptyComponent - **INHERITS** -> serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- serialization.FoundItemException - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- serialization.SerializableComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- serialization.SerializableComponent - **DECLARES_METHOD** -> serialization.SerializableComponent.weak_eq (Runtime class dictionary)
- serialization.SerializableComponent - **DECLARES_METHOD** -> serialization.SerializableComponent.to_dict (Runtime class dictionary)
- serialization.SerializableComponent - **DECLARES_METHOD** -> serialization.SerializableComponent._SerializableComponent__writeStr (Runtime class dictionary)
- serialization.SerializableComponent - **DECLARES_METHOD** -> serialization.SerializableComponent.isFilled (Runtime class dictionary)
- serialization.SerializableComponent - **DECLARES_METHOD** -> serialization.SerializableComponent.copy (Runtime class dictionary)
- serialization.SerializableComponent - **DECLARES_METHOD** -> serialization.SerializableComponent._SerializableComponent__eq (Runtime class dictionary)
- serialization - **IMPORTS** -> serialization.utils (Runtime module namespace reference)
- serialization.ComponentBinSerializer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- serialization.ComponentBinSerializer - **DECLARES_METHOD** -> serialization.ComponentBinSerializer.serialize (Runtime class dictionary)
- serialization.ComponentBinSerializer - **DECLARES_METHOD** -> serialization.ComponentBinSerializer._ComponentBinSerializer__serializeString (Runtime class dictionary)
- serialization.ComponentBinSerializer - **DECLARES_METHOD** -> serialization.ComponentBinSerializer._ComponentBinSerializer__serializeCustomType (Runtime class dictionary)
- serialization.ComponentBinSerializer - **DECLARES_METHOD** -> serialization.ComponentBinSerializer._ComponentBinSerializer__serializeArray (Runtime class dictionary)
- serialization.ComponentBinSerializer - **DECLARES_METHOD** -> serialization.ComponentBinSerializer._ComponentBinSerializer__serialize (Runtime class dictionary)
- serialization.SerializationException - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- serialization - **IMPORTS** -> serialization.component_bin_serializer (Runtime module namespace reference)
- serialization - **IMPORTS** -> serialization.field (Runtime module namespace reference)
- serialization - **IMPORTS** -> serialization.component_bin_deserializer (Runtime module namespace reference)
- serialization.FieldType - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- serialization.FieldType - **DECLARES_METHOD** -> serialization.FieldType._replace (Runtime class dictionary)
- serialization.FieldType - **DECLARES_PROPERTY** -> serialization.FieldType.default (Runtime property descriptor)
- serialization.FieldType - **DECLARES_METHOD** -> serialization.FieldType._make (Runtime class dictionary)
- serialization.FieldType - **DECLARES_METHOD** -> serialization.FieldType._asdict (Runtime class dictionary)
- serialization.FieldType - **DECLARES_PROPERTY** -> serialization.FieldType.flags (Runtime property descriptor)
- serialization.FieldType - **DECLARES_PROPERTY** -> serialization.FieldType.type (Runtime property descriptor)
- serialization - **IMPORTS** -> serialization.components (Runtime module namespace reference)
- serialization.ComponentBinDeserializer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- serialization.ComponentBinDeserializer - **DECLARES_METHOD** -> serialization.ComponentBinDeserializer.decode (Runtime class dictionary)
- serialization.ComponentBinDeserializer - **DECLARES_METHOD** -> serialization.ComponentBinDeserializer._ComponentBinDeserializer__decodeCustomType (Runtime class dictionary)
- serialization.ComponentBinDeserializer - **DECLARES_METHOD** -> serialization.ComponentBinDeserializer._ComponentBinDeserializer__decodeString (Runtime class dictionary)
- serialization.ComponentBinDeserializer - **DECLARES_METHOD** -> serialization.ComponentBinDeserializer._ComponentBinDeserializer__decodeArray (Runtime class dictionary)
- serialization.ComponentBinDeserializer - **DECLARES_METHOD** -> serialization.ComponentBinDeserializer.hasItem (Runtime class dictionary)
- serialization - **IMPORTS** -> serialization.exceptions (Runtime module namespace reference)
- serialization - **IMPORTS** -> serialization.definitions (Runtime module namespace reference)