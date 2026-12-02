# serialization.serializable_component

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/serialization.serializable_component
- **Objects:** 41
- **Updated:** 2026-12-02 11:22:43

## Objects

### serialization.serializable_component

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/serialization/serializable_component.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "Any", 
    "FastStringIO", 
    "FieldFlags", 
    "FieldType", 
    "FieldTypes", 
    "Math", 
    "MutableMapping", 
    "OrderedDict", 
    "SerializableComponent", 
    "SerializableComponentChildType", 
    "TypeVar", 
    "absolute_import", 
    "iteritems"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.serializable_component.Any

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.serializable_component.FastStringIO

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

StringIO([s]) -- Return a StringIO-like stream for reading or writing

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.serializable_component.FieldFlags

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

### serialization.serializable_component.FieldFlags._member_type_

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
  "owner_class": "serialization.serializable_component.FieldFlags"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### serialization.serializable_component.FieldType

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

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.serializable_component.FieldType._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.serializable_component.FieldType"
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.serializable_component.FieldType._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new FieldType object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.serializable_component.FieldType"
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.serializable_component.FieldType._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new FieldType object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.serializable_component.FieldType"
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.serializable_component.FieldType.default

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "serialization.serializable_component.FieldType"
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.serializable_component.FieldType.flags

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "serialization.serializable_component.FieldType"
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.serializable_component.FieldType.type

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "serialization.serializable_component.FieldType"
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.serializable_component.FieldTypes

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

### serialization.serializable_component.MutableMapping

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "_abcoll.MutableMapping", 
    "typing.Mapping"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.serializable_component.MutableMapping._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.serializable_component.MutableMapping"
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.serializable_component.OrderedDict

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

### serialization.serializable_component.OrderedDict.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.serializable_component.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.serializable_component.OrderedDict.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.serializable_component.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.serializable_component.OrderedDict.fromkeys

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.serializable_component.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.serializable_component.OrderedDict.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.serializable_component.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.serializable_component.OrderedDict.iteritems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.serializable_component.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.serializable_component.OrderedDict.iterkeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.serializable_component.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.serializable_component.OrderedDict.itervalues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.serializable_component.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.serializable_component.OrderedDict.keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.serializable_component.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.serializable_component.OrderedDict.move_to_end

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.serializable_component.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.serializable_component.OrderedDict.pop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.serializable_component.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.serializable_component.OrderedDict.popitem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.serializable_component.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.serializable_component.OrderedDict.setdefault

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.serializable_component.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.serializable_component.OrderedDict.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.serializable_component.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.serializable_component.OrderedDict.values

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.serializable_component.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.serializable_component.SerializableComponent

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

### serialization.serializable_component.SerializableComponent._SerializableComponent__eq

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other, ignoreFlags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.serializable_component.SerializableComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.serializable_component.SerializableComponent._SerializableComponent__writeStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stream)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.serializable_component.SerializableComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.serializable_component.SerializableComponent.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.serializable_component.SerializableComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.serializable_component.SerializableComponent.isFilled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.serializable_component.SerializableComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.serializable_component.SerializableComponent.to_dict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.serializable_component.SerializableComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.serializable_component.SerializableComponent.weak_eq

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.serializable_component.SerializableComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.serializable_component.SerializableComponentChildType

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.serializable_component.TypeVar

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_get_type_vars"
  ], 
  "bases": [
    "typing._TypingBase"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.serializable_component.TypeVar._get_type_vars

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tvars)

**Attributes and Metadata (JSON):**

{
  "owner_class": "serialization.serializable_component.TypeVar"
}

**Additional Topics:** Equipment and Consumables, User Interface

### serialization.serializable_component.iteritems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- serialization.serializable_component.OrderedDict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- serialization.serializable_component.OrderedDict - **INHERITS** -> _abcoll.MutableMapping (Runtime class __bases__)
- serialization.serializable_component.OrderedDict - **DECLARES_METHOD** -> serialization.serializable_component.OrderedDict.keys (Runtime class dictionary)
- serialization.serializable_component.OrderedDict - **DECLARES_METHOD** -> serialization.serializable_component.OrderedDict.iteritems (Runtime class dictionary)
- serialization.serializable_component.OrderedDict - **DECLARES_METHOD** -> serialization.serializable_component.OrderedDict.update (Runtime class dictionary)
- serialization.serializable_component.OrderedDict - **DECLARES_METHOD** -> serialization.serializable_component.OrderedDict.pop (Runtime class dictionary)
- serialization.serializable_component.OrderedDict - **DECLARES_METHOD** -> serialization.serializable_component.OrderedDict.move_to_end (Runtime class dictionary)
- serialization.serializable_component.OrderedDict - **DECLARES_METHOD** -> serialization.serializable_component.OrderedDict.popitem (Runtime class dictionary)
- serialization.serializable_component.OrderedDict - **DECLARES_METHOD** -> serialization.serializable_component.OrderedDict.copy (Runtime class dictionary)
- serialization.serializable_component.OrderedDict - **DECLARES_METHOD** -> serialization.serializable_component.OrderedDict.iterkeys (Runtime class dictionary)
- serialization.serializable_component.OrderedDict - **DECLARES_METHOD** -> serialization.serializable_component.OrderedDict.fromkeys (Runtime class dictionary)
- serialization.serializable_component.OrderedDict - **DECLARES_METHOD** -> serialization.serializable_component.OrderedDict.setdefault (Runtime class dictionary)
- serialization.serializable_component.OrderedDict - **DECLARES_METHOD** -> serialization.serializable_component.OrderedDict.items (Runtime class dictionary)
- serialization.serializable_component.OrderedDict - **DECLARES_METHOD** -> serialization.serializable_component.OrderedDict.clear (Runtime class dictionary)
- serialization.serializable_component.OrderedDict - **DECLARES_METHOD** -> serialization.serializable_component.OrderedDict.values (Runtime class dictionary)
- serialization.serializable_component.OrderedDict - **DECLARES_METHOD** -> serialization.serializable_component.OrderedDict.itervalues (Runtime class dictionary)
- serialization.serializable_component.SerializableComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- serialization.serializable_component.SerializableComponent - **DECLARES_METHOD** -> serialization.serializable_component.SerializableComponent.weak_eq (Runtime class dictionary)
- serialization.serializable_component.SerializableComponent - **DECLARES_METHOD** -> serialization.serializable_component.SerializableComponent.to_dict (Runtime class dictionary)
- serialization.serializable_component.SerializableComponent - **DECLARES_METHOD** -> serialization.serializable_component.SerializableComponent._SerializableComponent__writeStr (Runtime class dictionary)
- serialization.serializable_component.SerializableComponent - **DECLARES_METHOD** -> serialization.serializable_component.SerializableComponent.isFilled (Runtime class dictionary)
- serialization.serializable_component.SerializableComponent - **DECLARES_METHOD** -> serialization.serializable_component.SerializableComponent.copy (Runtime class dictionary)
- serialization.serializable_component.SerializableComponent - **DECLARES_METHOD** -> serialization.serializable_component.SerializableComponent._SerializableComponent__eq (Runtime class dictionary)
- serialization.serializable_component.FieldTypes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- serialization.serializable_component.FieldType - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- serialization.serializable_component.FieldType - **DECLARES_METHOD** -> serialization.serializable_component.FieldType._replace (Runtime class dictionary)
- serialization.serializable_component.FieldType - **DECLARES_PROPERTY** -> serialization.serializable_component.FieldType.default (Runtime property descriptor)
- serialization.serializable_component.FieldType - **DECLARES_METHOD** -> serialization.serializable_component.FieldType._make (Runtime class dictionary)
- serialization.serializable_component.FieldType - **DECLARES_METHOD** -> serialization.serializable_component.FieldType._asdict (Runtime class dictionary)
- serialization.serializable_component.FieldType - **DECLARES_PROPERTY** -> serialization.serializable_component.FieldType.flags (Runtime property descriptor)
- serialization.serializable_component.FieldType - **DECLARES_PROPERTY** -> serialization.serializable_component.FieldType.type (Runtime property descriptor)
- serialization.serializable_component.TypeVar - **INHERITS** -> typing._TypingBase (Runtime class __bases__)
- serialization.serializable_component.TypeVar - **DECLARES_METHOD** -> serialization.serializable_component.TypeVar._get_type_vars (Runtime class dictionary)
- serialization.serializable_component.MutableMapping - **INHERITS** -> _abcoll.MutableMapping (Runtime class __bases__)
- serialization.serializable_component.MutableMapping - **INHERITS** -> typing.Mapping (Runtime class __bases__)
- serialization.serializable_component.MutableMapping - **DECLARES_METHOD** -> serialization.serializable_component.MutableMapping._gorg (Runtime class dictionary)
- serialization.serializable_component - **IMPORTS** -> Math (Runtime module namespace reference)
- serialization.serializable_component.FieldFlags - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- serialization.serializable_component.FieldFlags - **DECLARES_METHOD** -> serialization.serializable_component.FieldFlags._member_type_ (Runtime class dictionary)