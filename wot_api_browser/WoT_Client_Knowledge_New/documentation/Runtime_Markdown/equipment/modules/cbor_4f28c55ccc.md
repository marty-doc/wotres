# cbor

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/cbor
- **Objects:** 15
- **Updated:** 2026-12-02 10:57:52

## Objects

### cbor

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/site-packages/cbor-1.0.0/cbor/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ClassTag", 
    "Tag", 
    "TagMapper", 
    "UnknownTagException", 
    "VERSION", 
    "cbor", 
    "dump", 
    "dumps", 
    "load", 
    "loads", 
    "tagmap"
  ]
}

### cbor.ClassTag

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### cbor.Tag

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

### cbor.TagMapper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "decode", 
    "dump", 
    "dumps", 
    "encode", 
    "load", 
    "loads"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cbor.TagMapper.decode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, obj)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cbor.TagMapper"
}

### cbor.TagMapper.dump

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, obj, fp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cbor.TagMapper"
}

### cbor.TagMapper.dumps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, obj)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cbor.TagMapper"
}

### cbor.TagMapper.encode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, obj)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cbor.TagMapper"
}

### cbor.TagMapper.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cbor.TagMapper"
}

### cbor.TagMapper.loads

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, blob)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cbor.TagMapper"
}

### cbor.UnknownTagException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.BaseException"
  ]
}

**Additional Topics:** Logging and Diagnostics

### cbor.dump

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### cbor.dumps

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### cbor.load

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (fp)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### cbor.loads

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- cbor.ClassTag - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cbor - **IMPORTS** -> cbor.VERSION (Runtime module namespace reference)
- cbor.UnknownTagException - **INHERITS** -> exceptions.BaseException (Runtime class __bases__)
- cbor.Tag - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cbor - **IMPORTS** -> cbor.tagmap (Runtime module namespace reference)
- cbor - **IMPORTS** -> cbor.cbor (Runtime module namespace reference)
- cbor.TagMapper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cbor.TagMapper - **DECLARES_METHOD** -> cbor.TagMapper.load (Runtime class dictionary)
- cbor.TagMapper - **DECLARES_METHOD** -> cbor.TagMapper.dumps (Runtime class dictionary)
- cbor.TagMapper - **DECLARES_METHOD** -> cbor.TagMapper.dump (Runtime class dictionary)
- cbor.TagMapper - **DECLARES_METHOD** -> cbor.TagMapper.decode (Runtime class dictionary)
- cbor.TagMapper - **DECLARES_METHOD** -> cbor.TagMapper.encode (Runtime class dictionary)
- cbor.TagMapper - **DECLARES_METHOD** -> cbor.TagMapper.loads (Runtime class dictionary)