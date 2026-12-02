# cbor.tagmap

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/cbor.tagmap
- **Objects:** 21
- **Updated:** 2026-12-02 10:57:52

## Objects

### cbor.tagmap

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/site-packages/cbor-1.0.0/cbor/tagmap.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "CBOR_TAG_CBOR", 
    "ClassTag", 
    "Tag", 
    "TagMapper", 
    "UnknownTagException", 
    "WrappedCBOR", 
    "_IS_PY3", 
    "dump", 
    "dumps", 
    "load", 
    "loads"
  ]
}

### cbor.tagmap.CBOR_TAG_CBOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

24

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### cbor.tagmap.ClassTag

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

### cbor.tagmap.Tag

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

### cbor.tagmap.TagMapper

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

### cbor.tagmap.TagMapper.decode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, obj)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cbor.tagmap.TagMapper"
}

### cbor.tagmap.TagMapper.dump

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, obj, fp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cbor.tagmap.TagMapper"
}

### cbor.tagmap.TagMapper.dumps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, obj)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cbor.tagmap.TagMapper"
}

### cbor.tagmap.TagMapper.encode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, obj)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cbor.tagmap.TagMapper"
}

### cbor.tagmap.TagMapper.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cbor.tagmap.TagMapper"
}

### cbor.tagmap.TagMapper.loads

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, blob)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cbor.tagmap.TagMapper"
}

### cbor.tagmap.UnknownTagException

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

### cbor.tagmap.WrappedCBOR

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "dump", 
    "dumps", 
    "wrap"
  ], 
  "bases": [
    "cbor.tagmap.ClassTag"
  ]
}

### cbor.tagmap.WrappedCBOR.dump

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ob, fp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cbor.tagmap.WrappedCBOR"
}

### cbor.tagmap.WrappedCBOR.dumps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ob)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cbor.tagmap.WrappedCBOR"
}

### cbor.tagmap.WrappedCBOR.wrap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ob)

**Attributes and Metadata (JSON):**

{
  "owner_class": "cbor.tagmap.WrappedCBOR"
}

### cbor.tagmap._IS_PY3

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### cbor.tagmap.dump

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### cbor.tagmap.dumps

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### cbor.tagmap.load

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (fp)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### cbor.tagmap.loads

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- cbor.tagmap.UnknownTagException - **INHERITS** -> exceptions.BaseException (Runtime class __bases__)
- cbor.tagmap.WrappedCBOR - **INHERITS** -> cbor.tagmap.ClassTag (Runtime class __bases__)
- cbor.tagmap.WrappedCBOR - **DECLARES_METHOD** -> cbor.tagmap.WrappedCBOR.dumps (Runtime class dictionary)
- cbor.tagmap.WrappedCBOR - **DECLARES_METHOD** -> cbor.tagmap.WrappedCBOR.dump (Runtime class dictionary)
- cbor.tagmap.WrappedCBOR - **DECLARES_METHOD** -> cbor.tagmap.WrappedCBOR.wrap (Runtime class dictionary)
- cbor.tagmap.ClassTag - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cbor.tagmap.Tag - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cbor.tagmap.TagMapper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- cbor.tagmap.TagMapper - **DECLARES_METHOD** -> cbor.tagmap.TagMapper.load (Runtime class dictionary)
- cbor.tagmap.TagMapper - **DECLARES_METHOD** -> cbor.tagmap.TagMapper.dumps (Runtime class dictionary)
- cbor.tagmap.TagMapper - **DECLARES_METHOD** -> cbor.tagmap.TagMapper.dump (Runtime class dictionary)
- cbor.tagmap.TagMapper - **DECLARES_METHOD** -> cbor.tagmap.TagMapper.decode (Runtime class dictionary)
- cbor.tagmap.TagMapper - **DECLARES_METHOD** -> cbor.tagmap.TagMapper.encode (Runtime class dictionary)
- cbor.tagmap.TagMapper - **DECLARES_METHOD** -> cbor.tagmap.TagMapper.loads (Runtime class dictionary)