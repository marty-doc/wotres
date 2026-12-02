# resource_helper

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/resource_helper
- **Objects:** 39
- **Updated:** 2026-12-02 11:22:34

## Objects

### resource_helper

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/resource_helper.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "LOG_CURRENT_EXCEPTION", 
    "RESOURCE_ITEM_TYPE", 
    "ResMgr", 
    "ResourceCtx", 
    "ResourceError", 
    "ResourceItem", 
    "SoftException", 
    "_ITEM_VALUE_READERS", 
    "_readItemType", 
    "absolute_import", 
    "basestring", 
    "contextmanager", 
    "getIterator", 
    "getRoot", 
    "getSubSection", 
    "importlib", 
    "inspect", 
    "namedtuple", 
    "purgeResource", 
    "readBoolItem", 
    "readClassItem", 
    "readDict", 
    "readFloatItem", 
    "readIntItem", 
    "readItem", 
    "readItemAttr", 
    "readItemName", 
    "readList", 
    "readSeqPairs", 
    "readStringItem", 
    "readVector2Item", 
    "readVector3Item", 
    "readVector4Item", 
    "root_generator", 
    "root_iterator"
  ]
}

**Additional Topics:** Resources and Configuration

### resource_helper.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics, Resources and Configuration

### resource_helper.RESOURCE_ITEM_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "BOOL", 
    "CLASS", 
    "DICT", 
    "FLOAT", 
    "INTEGER", 
    "LIST", 
    "SEQ_PAIRS", 
    "STRING", 
    "URL", 
    "VECTOR2", 
    "VECTOR3", 
    "VECTOR4"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration

### resource_helper.ResourceCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "next", 
    "prev"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration

### resource_helper.ResourceCtx.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, section)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_helper.ResourceCtx"
}

**Additional Topics:** Resources and Configuration

### resource_helper.ResourceCtx.prev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_helper.ResourceCtx"
}

**Additional Topics:** Resources and Configuration

### resource_helper.ResourceError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

**Additional Topics:** Resources and Configuration

### resource_helper.ResourceItem

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_Item(type, name, value)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "name", 
    "type", 
    "value"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Resources and Configuration

### resource_helper.ResourceItem._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_helper.ResourceItem"
}

**Additional Topics:** Resources and Configuration

### resource_helper.ResourceItem._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _Item object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_helper.ResourceItem"
}

**Additional Topics:** Resources and Configuration

### resource_helper.ResourceItem._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _Item object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "resource_helper.ResourceItem"
}

**Additional Topics:** Resources and Configuration

### resource_helper.ResourceItem.name

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_helper.ResourceItem"
}

**Additional Topics:** Resources and Configuration

### resource_helper.ResourceItem.type

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_helper.ResourceItem"
}

**Additional Topics:** Resources and Configuration

### resource_helper.ResourceItem.value

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_helper.ResourceItem"
}

**Additional Topics:** Resources and Configuration

### resource_helper.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** Logging and Diagnostics, Resources and Configuration

### resource_helper._readItemType

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

### resource_helper.basestring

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

**Additional Topics:** Localization and Text, Resources and Configuration

### resource_helper.contextmanager

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text, Resources and Configuration

### resource_helper.getIterator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

### resource_helper.getRoot

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

### resource_helper.getSubSection

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### resource_helper.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

### resource_helper.purgeResource

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (filePath)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

### resource_helper.readBoolItem

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

### resource_helper.readClassItem

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

### resource_helper.readDict

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

### resource_helper.readFloatItem

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

### resource_helper.readIntItem

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

### resource_helper.readItem

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

### resource_helper.readItemAttr

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

### resource_helper.readItemName

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

### resource_helper.readList

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

### resource_helper.readSeqPairs

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

### resource_helper.readStringItem

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

### resource_helper.readVector2Item

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

### resource_helper.readVector3Item

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

### resource_helper.readVector4Item

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

### resource_helper.root_generator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

### resource_helper.root_iterator

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

## Relationships

- resource_helper - **IMPORTS** -> inspect (Runtime module namespace reference)
- resource_helper.ResourceItem - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- resource_helper.ResourceItem - **DECLARES_METHOD** -> resource_helper.ResourceItem._make (Runtime class dictionary)
- resource_helper.ResourceItem - **DECLARES_PROPERTY** -> resource_helper.ResourceItem.value (Runtime property descriptor)
- resource_helper.ResourceItem - **DECLARES_METHOD** -> resource_helper.ResourceItem._replace (Runtime class dictionary)
- resource_helper.ResourceItem - **DECLARES_METHOD** -> resource_helper.ResourceItem._asdict (Runtime class dictionary)
- resource_helper.ResourceItem - **DECLARES_PROPERTY** -> resource_helper.ResourceItem.type (Runtime property descriptor)
- resource_helper.ResourceItem - **DECLARES_PROPERTY** -> resource_helper.ResourceItem.name (Runtime property descriptor)
- resource_helper.RESOURCE_ITEM_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- resource_helper.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- resource_helper.basestring - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- resource_helper - **IMPORTS** -> importlib (Runtime module namespace reference)
- resource_helper - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- resource_helper.ResourceCtx - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- resource_helper.ResourceCtx - **DECLARES_METHOD** -> resource_helper.ResourceCtx.prev (Runtime class dictionary)
- resource_helper.ResourceCtx - **DECLARES_METHOD** -> resource_helper.ResourceCtx.next (Runtime class dictionary)
- resource_helper.ResourceError - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)