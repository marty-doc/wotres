# json.encoder

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/json.encoder
- **Objects:** 14
- **Updated:** 2026-12-02 11:20:22

## Objects

### json.encoder

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/Lib/json/encoder.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "ESCAPE", 
    "ESCAPE_ASCII", 
    "ESCAPE_DCT", 
    "FLOAT_REPR", 
    "HAS_UTF8", 
    "INFINITY", 
    "JSONEncoder", 
    "_make_iterencode", 
    "c_encode_basestring_ascii", 
    "c_make_encoder", 
    "encode_basestring", 
    "encode_basestring_ascii", 
    "i", 
    "py_encode_basestring_ascii", 
    "re"
  ]
}

### json.encoder.FLOAT_REPR

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

x.__repr__() <==> repr(x)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### json.encoder.INFINITY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

inf

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

### json.encoder.JSONEncoder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "default", 
    "encode", 
    "item_separator", 
    "iterencode", 
    "key_separator"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### json.encoder.JSONEncoder.default

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, o)

**Attributes and Metadata (JSON):**

{
  "owner_class": "json.encoder.JSONEncoder"
}

### json.encoder.JSONEncoder.encode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, o)

**Attributes and Metadata (JSON):**

{
  "owner_class": "json.encoder.JSONEncoder"
}

### json.encoder.JSONEncoder.iterencode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "json.encoder.JSONEncoder"
}

### json.encoder._make_iterencode

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### json.encoder.c_encode_basestring_ascii

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

encode_basestring_ascii(basestring) -> str

Return an ASCII-only JSON representation of a Python string

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### json.encoder.c_make_encoder

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_iterencode(obj, _current_indent_level) -> iterable

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "default", 
    "encoder", 
    "indent", 
    "item_separator", 
    "key_separator", 
    "markers", 
    "skipkeys", 
    "sort_keys"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### json.encoder.encode_basestring

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (s)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### json.encoder.encode_basestring_ascii

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

encode_basestring_ascii(basestring) -> str

Return an ASCII-only JSON representation of a Python string

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### json.encoder.i

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

31

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### json.encoder.py_encode_basestring_ascii

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (s)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- json.encoder.c_make_encoder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- json.encoder.JSONEncoder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- json.encoder.JSONEncoder - **DECLARES_METHOD** -> json.encoder.JSONEncoder.default (Runtime class dictionary)
- json.encoder.JSONEncoder - **DECLARES_METHOD** -> json.encoder.JSONEncoder.iterencode (Runtime class dictionary)
- json.encoder.JSONEncoder - **DECLARES_METHOD** -> json.encoder.JSONEncoder.encode (Runtime class dictionary)
- json.encoder - **IMPORTS** -> re (Runtime module namespace reference)