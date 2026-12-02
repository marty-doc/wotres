# copy_reg

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/copy_reg
- **Objects:** 12
- **Updated:** 2026-12-02 10:58:49

## Objects

### copy_reg

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/Lib/copy_reg.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_ClassType", 
    "_HEAPTYPE", 
    "_extension_cache", 
    "_extension_registry", 
    "_inverted_registry", 
    "_reconstructor", 
    "_reduce_ex", 
    "_slotnames", 
    "add_extension", 
    "clear_extension_cache", 
    "constructor", 
    "dispatch_table", 
    "pickle", 
    "pickle_complex", 
    "remove_extension"
  ]
}

### copy_reg._ClassType

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

classobj(name, bases, dict)

Create a class object.  The name must be a string; the second argument
a tuple of classes, and the third a dictionary.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### copy_reg._HEAPTYPE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

512

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### copy_reg._reconstructor

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls, base, state)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### copy_reg._reduce_ex

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (self, proto)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### copy_reg._slotnames

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### copy_reg.add_extension

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (module, name, code)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### copy_reg.clear_extension_cache

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### copy_reg.constructor

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (object)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### copy_reg.pickle

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### copy_reg.pickle_complex

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (c)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### copy_reg.remove_extension

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (module, name, code)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- copy_reg._ClassType - **INHERITS** -> __builtin__.object (Runtime class __bases__)