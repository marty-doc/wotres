# GarbageCollectionDebug

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/GarbageCollectionDebug
- **Objects:** 31
- **Updated:** 2026-12-02 10:56:51

## Objects

### GarbageCollectionDebug

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/GarbageCollectionDebug.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "DEBUG_MSG", 
    "ERROR_MSG", 
    "GC_DEBUG_FLAGS", 
    "LIMIT_LEN", 
    "MAX_DEPTH", 
    "MAX_LEN", 
    "TEST_COMPLEX_LEAK", 
    "TEST_SIMPLE_LEAK", 
    "TestLeak", 
    "UnicodeFileAdapter", 
    "absolute_import", 
    "createBasicLeak", 
    "createComplexLeak", 
    "createTestLeaks", 
    "gc", 
    "gcDebugEnable", 
    "gcDisable", 
    "gcDump", 
    "gcEnable", 
    "gcIsLeakDetect", 
    "gcWriteLog", 
    "getContents", 
    "getGarbageGraph", 
    "getObjectData", 
    "getObjectReferrers", 
    "get_all_unique_loops", 
    "get_graph_text_repr", 
    "get_loops_graph", 
    "get_refs", 
    "itertools", 
    "objgraph", 
    "print_function", 
    "re", 
    "saveOptimizedGarbage", 
    "sys"
  ]
}

**Additional Topics:** Logging and Diagnostics

### GarbageCollectionDebug.DEBUG_MSG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### GarbageCollectionDebug.ERROR_MSG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### GarbageCollectionDebug.GC_DEBUG_FLAGS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

32

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Logging and Diagnostics

### GarbageCollectionDebug.LIMIT_LEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Logging and Diagnostics

### GarbageCollectionDebug.MAX_DEPTH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Logging and Diagnostics

### GarbageCollectionDebug.MAX_LEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Logging and Diagnostics

### GarbageCollectionDebug.TEST_COMPLEX_LEAK

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Logging and Diagnostics

### GarbageCollectionDebug.TEST_SIMPLE_LEAK

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Logging and Diagnostics

### GarbageCollectionDebug.TestLeak

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": []
}

**Additional Topics:** Logging and Diagnostics

### GarbageCollectionDebug.UnicodeFileAdapter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "write", 
    "writelines"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Localization and Text, Logging and Diagnostics

### GarbageCollectionDebug.UnicodeFileAdapter.write

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GarbageCollectionDebug.UnicodeFileAdapter"
}

**Additional Topics:** Localization and Text, Logging and Diagnostics

### GarbageCollectionDebug.UnicodeFileAdapter.writelines

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lines)

**Attributes and Metadata (JSON):**

{
  "owner_class": "GarbageCollectionDebug.UnicodeFileAdapter"
}

**Additional Topics:** Localization and Text, Logging and Diagnostics

### GarbageCollectionDebug.createBasicLeak

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### GarbageCollectionDebug.createComplexLeak

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### GarbageCollectionDebug.createTestLeaks

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### GarbageCollectionDebug.gcDebugEnable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### GarbageCollectionDebug.gcDisable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### GarbageCollectionDebug.gcDump

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### GarbageCollectionDebug.gcEnable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### GarbageCollectionDebug.gcIsLeakDetect

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Detection and Visibility, Logging and Diagnostics

### GarbageCollectionDebug.gcWriteLog

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### GarbageCollectionDebug.getContents

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### GarbageCollectionDebug.getGarbageGraph

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (depth=0)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### GarbageCollectionDebug.getObjectData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### GarbageCollectionDebug.getObjectReferrers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, ignore)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### GarbageCollectionDebug.get_all_unique_loops

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (edges)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### GarbageCollectionDebug.get_graph_text_repr

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text, Logging and Diagnostics

### GarbageCollectionDebug.get_loops_graph

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### GarbageCollectionDebug.get_refs

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### GarbageCollectionDebug.saveOptimizedGarbage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (path)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

## Relationships

- GarbageCollectionDebug - **IMPORTS** -> objgraph (Runtime module namespace reference)
- GarbageCollectionDebug - **IMPORTS** -> gc (Runtime module namespace reference)
- GarbageCollectionDebug - **IMPORTS** -> sys (Runtime module namespace reference)
- GarbageCollectionDebug.UnicodeFileAdapter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- GarbageCollectionDebug.UnicodeFileAdapter - **DECLARES_METHOD** -> GarbageCollectionDebug.UnicodeFileAdapter.write (Runtime class dictionary)
- GarbageCollectionDebug.UnicodeFileAdapter - **DECLARES_METHOD** -> GarbageCollectionDebug.UnicodeFileAdapter.writelines (Runtime class dictionary)
- GarbageCollectionDebug - **IMPORTS** -> re (Runtime module namespace reference)
- GarbageCollectionDebug - **IMPORTS** -> itertools (Runtime module namespace reference)