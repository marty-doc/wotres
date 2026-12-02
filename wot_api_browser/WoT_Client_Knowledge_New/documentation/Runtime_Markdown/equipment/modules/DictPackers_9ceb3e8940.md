# DictPackers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/DictPackers
- **Objects:** 40
- **Updated:** 2026-12-02 10:56:49

## Objects

### DictPackers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/DictPackers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "DeltaPacker", 
    "DictPacker", 
    "LOG_ERROR", 
    "MergeDictPacker", 
    "Meta", 
    "SimpleDictPacker", 
    "ValueReplayPacker", 
    "absolute_import", 
    "basestring", 
    "copy", 
    "crc32", 
    "getMutability", 
    "partial", 
    "roundToInt", 
    "round_py2_style_int", 
    "viewitems", 
    "xrange"
  ]
}

### DictPackers.DeltaPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "pack", 
    "unpack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### DictPackers.DeltaPacker.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seq)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DictPackers.DeltaPacker"
}

### DictPackers.DeltaPacker.unpack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seq)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DictPackers.DeltaPacker"
}

### DictPackers.DictPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "checksum", 
    "getChecksum", 
    "getDefaultValue", 
    "pack", 
    "unpack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### DictPackers.DictPacker.checksum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (metaData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DictPackers.DictPacker"
}

**Additional Topics:** Security and Validation

### DictPackers.DictPacker.getChecksum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DictPackers.DictPacker"
}

**Additional Topics:** Security and Validation

### DictPackers.DictPacker.getDefaultValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DictPackers.DictPacker"
}

### DictPackers.DictPacker.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DictPackers.DictPacker"
}

### DictPackers.DictPacker.unpack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DictPackers.DictPacker"
}

### DictPackers.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### DictPackers.MergeDictPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "merge", 
    "meta", 
    "pack", 
    "unpack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### DictPackers.MergeDictPacker.merge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pack)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DictPackers.MergeDictPacker"
}

### DictPackers.MergeDictPacker.meta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DictPackers.MergeDictPacker"
}

### DictPackers.MergeDictPacker.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DictPackers.MergeDictPacker"
}

### DictPackers.MergeDictPacker.unpack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DictPackers.MergeDictPacker"
}

### DictPackers.Meta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_Meta__initDefaults", 
    "defaults", 
    "getDataByName", 
    "getDefaultValue", 
    "getDefaultValueByName", 
    "indexOf", 
    "meta", 
    "nameOf", 
    "names"
  ], 
  "bases": [
    "DictPackers.DictPacker"
  ]
}

### DictPackers.Meta._Meta__initDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DictPackers.Meta"
}

### DictPackers.Meta.defaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DictPackers.Meta"
}

### DictPackers.Meta.getDataByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DictPackers.Meta"
}

### DictPackers.Meta.getDefaultValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DictPackers.Meta"
}

### DictPackers.Meta.getDefaultValueByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DictPackers.Meta"
}

### DictPackers.Meta.indexOf

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DictPackers.Meta"
}

### DictPackers.Meta.meta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DictPackers.Meta"
}

### DictPackers.Meta.nameOf

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DictPackers.Meta"
}

### DictPackers.Meta.names

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DictPackers.Meta"
}

### DictPackers.SimpleDictPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "pack", 
    "unpack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### DictPackers.SimpleDictPacker.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DictPackers.SimpleDictPacker"
}

### DictPackers.SimpleDictPacker.unpack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DictPackers.SimpleDictPacker"
}

### DictPackers.ValueReplayPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "pack", 
    "unpack"
  ], 
  "bases": []
}

**Additional Topics:** Replays and Battle Recording

### DictPackers.ValueReplayPacker.pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DictPackers.ValueReplayPacker"
}

**Additional Topics:** Replays and Battle Recording

### DictPackers.ValueReplayPacker.unpack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "DictPackers.ValueReplayPacker"
}

**Additional Topics:** Replays and Battle Recording

### DictPackers.basestring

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

**Additional Topics:** Localization and Text

### DictPackers.crc32

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

(data, oldcrc = 0) -> newcrc. Compute CRC-32 incrementally

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### DictPackers.getMutability

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (transportType, default)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### DictPackers.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### DictPackers.roundToInt

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (val)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### DictPackers.round_py2_style_int

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization

### DictPackers.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### DictPackers.xrange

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

## Relationships

- DictPackers.basestring - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- DictPackers.Meta - **INHERITS** -> DictPackers.DictPacker (Runtime class __bases__)
- DictPackers.Meta - **DECLARES_METHOD** -> DictPackers.Meta._Meta__initDefaults (Runtime class dictionary)
- DictPackers.Meta - **DECLARES_METHOD** -> DictPackers.Meta.getDataByName (Runtime class dictionary)
- DictPackers.Meta - **DECLARES_METHOD** -> DictPackers.Meta.nameOf (Runtime class dictionary)
- DictPackers.Meta - **DECLARES_METHOD** -> DictPackers.Meta.indexOf (Runtime class dictionary)
- DictPackers.Meta - **DECLARES_METHOD** -> DictPackers.Meta.meta (Runtime class dictionary)
- DictPackers.Meta - **DECLARES_METHOD** -> DictPackers.Meta.names (Runtime class dictionary)
- DictPackers.Meta - **DECLARES_METHOD** -> DictPackers.Meta.defaults (Runtime class dictionary)
- DictPackers.Meta - **DECLARES_METHOD** -> DictPackers.Meta.getDefaultValueByName (Runtime class dictionary)
- DictPackers.Meta - **DECLARES_METHOD** -> DictPackers.Meta.getDefaultValue (Runtime class dictionary)
- DictPackers.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- DictPackers.MergeDictPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- DictPackers.MergeDictPacker - **DECLARES_METHOD** -> DictPackers.MergeDictPacker.merge (Runtime class dictionary)
- DictPackers.MergeDictPacker - **DECLARES_METHOD** -> DictPackers.MergeDictPacker.meta (Runtime class dictionary)
- DictPackers.MergeDictPacker - **DECLARES_METHOD** -> DictPackers.MergeDictPacker.unpack (Runtime class dictionary)
- DictPackers.MergeDictPacker - **DECLARES_METHOD** -> DictPackers.MergeDictPacker.pack (Runtime class dictionary)
- DictPackers.DeltaPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- DictPackers.DeltaPacker - **DECLARES_METHOD** -> DictPackers.DeltaPacker.unpack (Runtime class dictionary)
- DictPackers.DeltaPacker - **DECLARES_METHOD** -> DictPackers.DeltaPacker.pack (Runtime class dictionary)
- DictPackers.xrange - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- DictPackers.DictPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- DictPackers.DictPacker - **DECLARES_METHOD** -> DictPackers.DictPacker.getDefaultValue (Runtime class dictionary)
- DictPackers.DictPacker - **DECLARES_METHOD** -> DictPackers.DictPacker.getChecksum (Runtime class dictionary)
- DictPackers.DictPacker - **DECLARES_METHOD** -> DictPackers.DictPacker.checksum (Runtime class dictionary)
- DictPackers.DictPacker - **DECLARES_METHOD** -> DictPackers.DictPacker.unpack (Runtime class dictionary)
- DictPackers.DictPacker - **DECLARES_METHOD** -> DictPackers.DictPacker.pack (Runtime class dictionary)
- DictPackers.ValueReplayPacker - **DECLARES_METHOD** -> DictPackers.ValueReplayPacker.unpack (Runtime class dictionary)
- DictPackers.ValueReplayPacker - **DECLARES_METHOD** -> DictPackers.ValueReplayPacker.pack (Runtime class dictionary)
- DictPackers - **IMPORTS** -> copy (Runtime module namespace reference)
- DictPackers.SimpleDictPacker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- DictPackers.SimpleDictPacker - **DECLARES_METHOD** -> DictPackers.SimpleDictPacker.unpack (Runtime class dictionary)
- DictPackers.SimpleDictPacker - **DECLARES_METHOD** -> DictPackers.SimpleDictPacker.pack (Runtime class dictionary)