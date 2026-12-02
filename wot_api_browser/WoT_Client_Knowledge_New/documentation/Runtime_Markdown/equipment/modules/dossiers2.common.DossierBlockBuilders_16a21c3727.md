# dossiers2.common.DossierBlockBuilders

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/dossiers2.common.DossierBlockBuilders
- **Objects:** 132
- **Updated:** 2026-12-02 10:58:52

## Objects

### dossiers2.common.DossierBlockBuilders

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/dossiers2/common/DossierBlockBuilders.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 46, 
  "attribute_names": [
    "Any", 
    "BIT_STORAGES", 
    "BinarySetDossierBlockBuilder", 
    "BinarySetDossierBlockDescr", 
    "Callable", 
    "ComponentBinSerializer", 
    "Dict", 
    "DictBlockBuilder", 
    "DictDossierBlockDescr", 
    "DossierBlockDescrInterface", 
    "IBlockBuilderWithRecordsLayout", 
    "Iterable", 
    "LOG_ERROR", 
    "List", 
    "ListBlockBuilder", 
    "ListDossierBlockDescr", 
    "RECORDS", 
    "RECORD_INDICES", 
    "SerializableBlockBuilder", 
    "SerializableBlockDescr", 
    "SerializableComponent", 
    "SerializableComponentChildType", 
    "StaticDossierBlockDescr", 
    "StaticSizeBlockBuilder", 
    "TYPE_BLOCK_BUILDER", 
    "TYPE_CHECKING", 
    "Tuple", 
    "Type", 
    "Union", 
    "_SUPPORTED_FORMATS", 
    "absolute_import", 
    "array", 
    "range", 
    "struct", 
    "typing", 
    "viewitems", 
    "viewvalues", 
    "weakref", 
    "xrange", 
    "zip"
  ]
}

### dossiers2.common.DossierBlockBuilders.Any

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_BinarySetDossierBlockBuilder__buildValueToPosition", 
    "build"
  ], 
  "bases": [
    "dossiers2.common.DossierBlockBuilders.IBlockBuilderWithRecordsLayout"
  ]
}

### dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockBuilder._BinarySetDossierBlockBuilder__buildValueToPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, valueNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockBuilder"
}

### dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockBuilder.build

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockBuilder"
}

### dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_BinarySetDossierBlockDescr__cleanEmptyBytes", 
    "_BinarySetDossierBlockDescr__findSizeDiff", 
    "_BinarySetDossierBlockDescr__toSet", 
    "_BinarySetDossierBlockDescr__unpack", 
    "add", 
    "clear", 
    "eventsEnabled", 
    "expand", 
    "getChanges", 
    "remove", 
    "updateDossierCompDescr"
  ], 
  "bases": [
    "dossiers2.common.DossierBlocks.DossierBlockDescrInterface"
  ]
}

### dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr._BinarySetDossierBlockDescr__cleanEmptyBytes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr._BinarySetDossierBlockDescr__findSizeDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr._BinarySetDossierBlockDescr__toSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr._BinarySetDossierBlockDescr__unpack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, packedStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr.add

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr.expand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr.getChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr.updateDossierCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossierCompDescrArray, offset, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.Callable

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "_abcoll.Callable", 
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Python API and Object Model

### dossiers2.common.DossierBlockBuilders.Callable._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.Callable"
}

**Additional Topics:** Client-Server Communication, Python API and Object Model

### dossiers2.common.DossierBlockBuilders.ComponentBinSerializer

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

### dossiers2.common.DossierBlockBuilders.ComponentBinSerializer._ComponentBinSerializer__serialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, itemType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.ComponentBinSerializer"
}

**Additional Topics:** Entities and Components, User Interface

### dossiers2.common.DossierBlockBuilders.ComponentBinSerializer._ComponentBinSerializer__serializeArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, itemType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.ComponentBinSerializer"
}

**Additional Topics:** Entities and Components, User Interface

### dossiers2.common.DossierBlockBuilders.ComponentBinSerializer._ComponentBinSerializer__serializeCustomType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, obj)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.ComponentBinSerializer"
}

**Additional Topics:** Entities and Components, User Interface

### dossiers2.common.DossierBlockBuilders.ComponentBinSerializer._ComponentBinSerializer__serializeString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.ComponentBinSerializer"
}

**Additional Topics:** Entities and Components, User Interface

### dossiers2.common.DossierBlockBuilders.ComponentBinSerializer.serialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, target)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.ComponentBinSerializer"
}

**Additional Topics:** Entities and Components, User Interface

### dossiers2.common.DossierBlockBuilders.Dict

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

### dossiers2.common.DossierBlockBuilders.Dict._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.Dict"
}

### dossiers2.common.DossierBlockBuilders.DictBlockBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "build"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### dossiers2.common.DossierBlockBuilders.DictBlockBuilder.build

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.DictBlockBuilder"
}

### dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "_DictDossierBlockDescr__unpack", 
    "clear", 
    "eventsEnabled", 
    "expand", 
    "get", 
    "getChanges", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "pop", 
    "setdefault", 
    "updateDossierCompDescr", 
    "values"
  ], 
  "bases": [
    "dossiers2.common.DossierBlocks.DossierBlockDescrInterface"
  ]
}

### dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr._DictDossierBlockDescr__unpack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr.expand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr.getChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr.iteritems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr.iterkeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr.itervalues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr.keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr.pop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr.setdefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, default)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr.updateDossierCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossierCompDescrArray, offset, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr.values

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.DossierBlockDescrInterface

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "clear", 
    "eventsEnabled", 
    "expand", 
    "getChanges", 
    "updateDossierCompDescr"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### dossiers2.common.DossierBlockBuilders.DossierBlockDescrInterface.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.DossierBlockDescrInterface"
}

### dossiers2.common.DossierBlockBuilders.DossierBlockDescrInterface.expand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.DossierBlockDescrInterface"
}

### dossiers2.common.DossierBlockBuilders.DossierBlockDescrInterface.getChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.DossierBlockDescrInterface"
}

### dossiers2.common.DossierBlockBuilders.DossierBlockDescrInterface.updateDossierCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossierCompDescrArray, offset, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.DossierBlockDescrInterface"
}

### dossiers2.common.DossierBlockBuilders.IBlockBuilderWithRecordsLayout

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "build", 
    "name", 
    "recordsLayout"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### dossiers2.common.DossierBlockBuilders.IBlockBuilderWithRecordsLayout.build

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.IBlockBuilderWithRecordsLayout"
}

### dossiers2.common.DossierBlockBuilders.Iterable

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
    "_abcoll.Iterable", 
    "typing.Generic"
  ]
}

### dossiers2.common.DossierBlockBuilders.Iterable._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.Iterable"
}

### dossiers2.common.DossierBlockBuilders.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.common.DossierBlockBuilders.List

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
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

### dossiers2.common.DossierBlockBuilders.List._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.List"
}

### dossiers2.common.DossierBlockBuilders.ListBlockBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "build"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### dossiers2.common.DossierBlockBuilders.ListBlockBuilder.build

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.ListBlockBuilder"
}

### dossiers2.common.DossierBlockBuilders.ListDossierBlockDescr

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_ListDossierBlockDescr__unpack", 
    "append", 
    "clear", 
    "count", 
    "eventsEnabled", 
    "expand", 
    "extend", 
    "getChanges", 
    "remove", 
    "updateDossierCompDescr"
  ], 
  "bases": [
    "dossiers2.common.DossierBlocks.DossierBlockDescrInterface"
  ]
}

### dossiers2.common.DossierBlockBuilders.ListDossierBlockDescr._ListDossierBlockDescr__unpack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.ListDossierBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.ListDossierBlockDescr.append

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.ListDossierBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.ListDossierBlockDescr.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.ListDossierBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.ListDossierBlockDescr.count

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.ListDossierBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.ListDossierBlockDescr.expand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.ListDossierBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.ListDossierBlockDescr.extend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.ListDossierBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.ListDossierBlockDescr.getChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.ListDossierBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.ListDossierBlockDescr.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.ListDossierBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.ListDossierBlockDescr.updateDossierCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossierCompDescrArray, offset, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.ListDossierBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.SerializableBlockBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "build"
  ], 
  "bases": [
    "dossiers2.common.DossierBlockBuilders.IBlockBuilderWithRecordsLayout"
  ]
}

### dossiers2.common.DossierBlockBuilders.SerializableBlockBuilder.build

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.SerializableBlockBuilder"
}

### dossiers2.common.DossierBlockBuilders.SerializableBlockDescr

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "clear", 
    "expand", 
    "get", 
    "getChanges", 
    "updateDossierCompDescr"
  ], 
  "bases": [
    "dossiers2.common.DossierBlocks.DossierBlockDescrInterface"
  ]
}

### dossiers2.common.DossierBlockBuilders.SerializableBlockDescr.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.SerializableBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.SerializableBlockDescr.expand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.SerializableBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.SerializableBlockDescr.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.SerializableBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.SerializableBlockDescr.getChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.SerializableBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.SerializableBlockDescr.updateDossierCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossierCompDescrArray, offset, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.SerializableBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.SerializableComponent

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

### dossiers2.common.DossierBlockBuilders.SerializableComponent._SerializableComponent__eq

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other, ignoreFlags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.SerializableComponent"
}

**Additional Topics:** Entities and Components, User Interface

### dossiers2.common.DossierBlockBuilders.SerializableComponent._SerializableComponent__writeStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stream)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.SerializableComponent"
}

**Additional Topics:** Entities and Components, User Interface

### dossiers2.common.DossierBlockBuilders.SerializableComponent.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.SerializableComponent"
}

**Additional Topics:** Entities and Components, User Interface

### dossiers2.common.DossierBlockBuilders.SerializableComponent.isFilled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.SerializableComponent"
}

**Additional Topics:** Entities and Components, User Interface

### dossiers2.common.DossierBlockBuilders.SerializableComponent.to_dict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.SerializableComponent"
}

**Additional Topics:** Entities and Components, User Interface

### dossiers2.common.DossierBlockBuilders.SerializableComponent.weak_eq

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.SerializableComponent"
}

**Additional Topics:** Entities and Components, User Interface

### dossiers2.common.DossierBlockBuilders.SerializableComponentChildType

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface

### dossiers2.common.DossierBlockBuilders.StaticDossierBlockDescr

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_StaticDossierBlockDescr__getValuesForPacking", 
    "clear", 
    "eventsEnabled", 
    "expand", 
    "get", 
    "getChanges", 
    "updateDossierCompDescr"
  ], 
  "bases": [
    "dossiers2.common.DossierBlocks.DossierBlockDescrInterface"
  ]
}

### dossiers2.common.DossierBlockBuilders.StaticDossierBlockDescr._StaticDossierBlockDescr__getValuesForPacking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.StaticDossierBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.StaticDossierBlockDescr.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.StaticDossierBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.StaticDossierBlockDescr.expand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.StaticDossierBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.StaticDossierBlockDescr.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.StaticDossierBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.StaticDossierBlockDescr.getChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.StaticDossierBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.StaticDossierBlockDescr.updateDossierCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossierCompDescrArray, offset, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.StaticDossierBlockDescr"
}

### dossiers2.common.DossierBlockBuilders.StaticSizeBlockBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "build"
  ], 
  "bases": [
    "dossiers2.common.DossierBlockBuilders.IBlockBuilderWithRecordsLayout"
  ]
}

### dossiers2.common.DossierBlockBuilders.StaticSizeBlockBuilder.build

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.StaticSizeBlockBuilder"
}

### dossiers2.common.DossierBlockBuilders.TYPE_BLOCK_BUILDER

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.common.DossierBlockBuilders.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### dossiers2.common.DossierBlockBuilders.Tuple

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### dossiers2.common.DossierBlockBuilders.Tuple._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.Tuple"
}

### dossiers2.common.DossierBlockBuilders.Type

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

### dossiers2.common.DossierBlockBuilders.Type._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.Type"
}

### dossiers2.common.DossierBlockBuilders.Union

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.common.DossierBlockBuilders.array

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

array(typecode [, initializer]) -> array

Return a new array whose items are restricted by typecode, and
initialized from the optional initializer value, which must be a list,
string or iterable over elements of the appropriate type.

Arrays represent basic values and behave very much like lists, except
the type of objects stored in them is constrained.

Methods:

append() -- append a new item to the end of the array
buffer_info() -- return information giving the current memory info
byteswap() -- byteswap all the items of the array
count() -- return number of occurrences of an object
extend() -- extend array by appending multiple elements from an iterable
fromfile() -- read items from a file object
fromlist() -- append items from the list
fromstring() -- append items from the string
index() -- return index of first occurrence of an object
insert() -- insert a new item into the array at a provided position
pop() -- remove and return item (default last)
read() -- DEPRECATED, use fromfile()
remove() -- remove first occurrence of an object
reverse() -- reverse the order of the items in the array
tofile() -- write all items to a file object
tolist() -- return the array converted to an ordinary list
tostring() -- return the array converted to a string
write() -- DEPRECATED, use tofile()

Attributes:

typecode -- the typecode character used to create the array
itemsize -- the length in bytes of one array item

**Attributes and Metadata (JSON):**

{
  "attribute_count": 50, 
  "attribute_names": [
    "append", 
    "buffer_info", 
    "byteswap", 
    "count", 
    "extend", 
    "fromfile", 
    "fromlist", 
    "fromstring", 
    "fromunicode", 
    "index", 
    "insert", 
    "itemsize", 
    "pop", 
    "read", 
    "remove", 
    "reverse", 
    "tofile", 
    "tolist", 
    "tostring", 
    "tounicode", 
    "typecode", 
    "write"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Store and Purchases, XML and Game Configuration

### dossiers2.common.DossierBlockBuilders.array.append

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

append(x)

Append new value x to the end of the array.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.array"
}

### dossiers2.common.DossierBlockBuilders.array.buffer_info

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

buffer_info() -> (address, length)

Return a tuple (address, length) giving the current memory address and
the length in items of the buffer used to hold array's contents
The length should be multiplied by the itemsize attribute to calculate
the buffer length in bytes.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.array"
}

**Additional Topics:** XML and Game Configuration

### dossiers2.common.DossierBlockBuilders.array.byteswap

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

byteswap()

Byteswap all items of the array.  If the items in the array are not 1, 2,
4, or 8 bytes in size, RuntimeError is raised.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.array"
}

### dossiers2.common.DossierBlockBuilders.array.count

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

count(x)

Return number of occurrences of x in the array.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.array"
}

### dossiers2.common.DossierBlockBuilders.array.extend

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

extend(array or iterable)

 Append items to the end of the array.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.array"
}

### dossiers2.common.DossierBlockBuilders.array.fromfile

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

fromfile(f, n)

Read n objects from the file object f and append them to the end of the
array.  Also called as read.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.array"
}

**Additional Topics:** Client-Server Communication

### dossiers2.common.DossierBlockBuilders.array.fromlist

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

fromlist(list)

Append items to array from list.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.array"
}

### dossiers2.common.DossierBlockBuilders.array.fromstring

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

fromstring(string)

Appends items from the string, interpreting it as an array of machine
values,as if it had been read from a file using the fromfile() method).

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.array"
}

### dossiers2.common.DossierBlockBuilders.array.fromunicode

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

fromunicode(ustr)

Extends this array with data from the unicode string ustr.
The array must be a type 'u' array; otherwise a ValueError
is raised.  Use array.fromstring(ustr.decode(...)) to
append Unicode data to an array of some other type.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.array"
}

**Additional Topics:** Localization and Text

### dossiers2.common.DossierBlockBuilders.array.index

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

index(x)

Return index of first occurrence of x in the array.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.array"
}

### dossiers2.common.DossierBlockBuilders.array.insert

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

insert(i,x)

Insert a new item x into the array before position i.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.array"
}

### dossiers2.common.DossierBlockBuilders.array.pop

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

pop([i])

Return the i-th element and delete it from the array. i defaults to -1.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.array"
}

### dossiers2.common.DossierBlockBuilders.array.read

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

fromfile(f, n)

Read n objects from the file object f and append them to the end of the
array.  Also called as read.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.array"
}

**Additional Topics:** Client-Server Communication

### dossiers2.common.DossierBlockBuilders.array.remove

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

remove(x)

Remove the first occurrence of x in the array.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.array"
}

### dossiers2.common.DossierBlockBuilders.array.reverse

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

reverse()

Reverse the order of the items in the array.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.array"
}

### dossiers2.common.DossierBlockBuilders.array.tofile

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tofile(f)

Write all items (as machine values) to the file object f.  Also called as
write.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.array"
}

**Additional Topics:** Client-Server Communication

### dossiers2.common.DossierBlockBuilders.array.tolist

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tolist() -> list

Convert array to an ordinary list with the same items.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.array"
}

### dossiers2.common.DossierBlockBuilders.array.tostring

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tostring() -> string

Convert the array to an array of machine values and return the string
representation.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.array"
}

### dossiers2.common.DossierBlockBuilders.array.tounicode

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tounicode() -> unicode

Convert the array to a unicode string.  The array must be
a type 'u' array; otherwise a ValueError is raised.  Use
array.tostring().decode() to obtain a unicode string from
an array of some other type.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.array"
}

**Additional Topics:** Localization and Text

### dossiers2.common.DossierBlockBuilders.array.write

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tofile(f)

Write all items (as machine values) to the file object f.  Also called as
write.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.array"
}

**Additional Topics:** Client-Server Communication

### dossiers2.common.DossierBlockBuilders.range

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_newrange__getitem_slice", 
    "count", 
    "index", 
    "start", 
    "step", 
    "stop"
  ], 
  "bases": [
    "_abcoll.Sequence"
  ]
}

### dossiers2.common.DossierBlockBuilders.range._newrange__getitem_slice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slce)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.range"
}

### dossiers2.common.DossierBlockBuilders.range.count

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.range"
}

### dossiers2.common.DossierBlockBuilders.range.index

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.range"
}

### dossiers2.common.DossierBlockBuilders.range.start

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dossiers2.common.DossierBlockBuilders.range"
}

### dossiers2.common.DossierBlockBuilders.range.step

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dossiers2.common.DossierBlockBuilders.range"
}

### dossiers2.common.DossierBlockBuilders.range.stop

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dossiers2.common.DossierBlockBuilders.range"
}

### dossiers2.common.DossierBlockBuilders.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### dossiers2.common.DossierBlockBuilders.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### dossiers2.common.DossierBlockBuilders.xrange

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

### dossiers2.common.DossierBlockBuilders.zip

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

izip(iter1 [,iter2 [...]]) --> izip object

Return a izip object whose .next() method returns a tuple where
the i-th element comes from the i-th iterable argument.  The .next()
method continues until the shortest iterable in the argument sequence
is exhausted and then it raises StopIteration.  Works like the zip()
function but consumes less memory by returning an iterator instead of
a list.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### dossiers2.common.DossierBlockBuilders.zip.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlockBuilders.zip"
}

## Relationships

- dossiers2.common.DossierBlockBuilders.ListDossierBlockDescr - **INHERITS** -> dossiers2.common.DossierBlocks.DossierBlockDescrInterface (Runtime class __bases__)
- dossiers2.common.DossierBlockBuilders.ListDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.ListDossierBlockDescr.append (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.ListDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.ListDossierBlockDescr.count (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.ListDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.ListDossierBlockDescr.extend (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.ListDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.ListDossierBlockDescr._ListDossierBlockDescr__unpack (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.ListDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.ListDossierBlockDescr.remove (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.ListDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.ListDossierBlockDescr.updateDossierCompDescr (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.ListDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.ListDossierBlockDescr.expand (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.ListDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.ListDossierBlockDescr.clear (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.ListDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.ListDossierBlockDescr.getChanges (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.xrange - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dossiers2.common.DossierBlockBuilders.List - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- dossiers2.common.DossierBlockBuilders.List - **INHERITS** -> typing.MutableSequence (Runtime class __bases__)
- dossiers2.common.DossierBlockBuilders.List - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.List._gorg (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockBuilder - **INHERITS** -> dossiers2.common.DossierBlockBuilders.IBlockBuilderWithRecordsLayout (Runtime class __bases__)
- dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockBuilder - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockBuilder.build (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockBuilder - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockBuilder._BinarySetDossierBlockBuilder__buildValueToPosition (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.Dict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- dossiers2.common.DossierBlockBuilders.Dict - **INHERITS** -> typing.MutableMapping (Runtime class __bases__)
- dossiers2.common.DossierBlockBuilders.Dict - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.Dict._gorg (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.IBlockBuilderWithRecordsLayout - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dossiers2.common.DossierBlockBuilders.IBlockBuilderWithRecordsLayout - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.IBlockBuilderWithRecordsLayout.build (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.SerializableBlockDescr - **INHERITS** -> dossiers2.common.DossierBlocks.DossierBlockDescrInterface (Runtime class __bases__)
- dossiers2.common.DossierBlockBuilders.SerializableBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.SerializableBlockDescr.clear (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.SerializableBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.SerializableBlockDescr.get (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.SerializableBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.SerializableBlockDescr.updateDossierCompDescr (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.SerializableBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.SerializableBlockDescr.expand (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.SerializableBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.SerializableBlockDescr.getChanges (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.array - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dossiers2.common.DossierBlockBuilders.array - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.array.fromlist (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.array - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.array.tounicode (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.array - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.array.reverse (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.array - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.array.index (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.array - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.array.read (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.array - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.array.pop (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.array - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.array.tofile (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.array - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.array.tostring (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.array - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.array.remove (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.array - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.array.extend (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.array - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.array.fromunicode (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.array - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.array.append (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.array - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.array.count (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.array - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.array.buffer_info (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.array - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.array.fromstring (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.array - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.array.insert (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.array - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.array.write (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.array - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.array.tolist (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.array - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.array.byteswap (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.array - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.array.fromfile (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.Type - **INHERITS** -> typing.Generic (Runtime class __bases__)
- dossiers2.common.DossierBlockBuilders.Type - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.Type._gorg (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.SerializableComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dossiers2.common.DossierBlockBuilders.SerializableComponent - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.SerializableComponent.weak_eq (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.SerializableComponent - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.SerializableComponent.to_dict (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.SerializableComponent - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.SerializableComponent._SerializableComponent__writeStr (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.SerializableComponent - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.SerializableComponent.isFilled (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.SerializableComponent - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.SerializableComponent.copy (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.SerializableComponent - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.SerializableComponent._SerializableComponent__eq (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr - **INHERITS** -> dossiers2.common.DossierBlocks.DossierBlockDescrInterface (Runtime class __bases__)
- dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr.expand (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr._BinarySetDossierBlockDescr__unpack (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr._BinarySetDossierBlockDescr__cleanEmptyBytes (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr._BinarySetDossierBlockDescr__toSet (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr._BinarySetDossierBlockDescr__findSizeDiff (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr.clear (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr.remove (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr.add (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr.updateDossierCompDescr (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.BinarySetDossierBlockDescr.getChanges (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.Callable - **INHERITS** -> _abcoll.Callable (Runtime class __bases__)
- dossiers2.common.DossierBlockBuilders.Callable - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dossiers2.common.DossierBlockBuilders.Callable - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.Callable._gorg (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.DossierBlockDescrInterface - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dossiers2.common.DossierBlockBuilders.DossierBlockDescrInterface - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.DossierBlockDescrInterface.updateDossierCompDescr (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.DossierBlockDescrInterface - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.DossierBlockDescrInterface.getChanges (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.DossierBlockDescrInterface - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.DossierBlockDescrInterface.clear (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.DossierBlockDescrInterface - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.DossierBlockDescrInterface.expand (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders - **IMPORTS** -> struct (Runtime module namespace reference)
- dossiers2.common.DossierBlockBuilders.zip - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dossiers2.common.DossierBlockBuilders.zip - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.zip.next (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.Tuple - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- dossiers2.common.DossierBlockBuilders.Tuple - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.Tuple._gorg (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.ComponentBinSerializer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dossiers2.common.DossierBlockBuilders.ComponentBinSerializer - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.ComponentBinSerializer.serialize (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.ComponentBinSerializer - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.ComponentBinSerializer._ComponentBinSerializer__serializeString (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.ComponentBinSerializer - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.ComponentBinSerializer._ComponentBinSerializer__serializeCustomType (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.ComponentBinSerializer - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.ComponentBinSerializer._ComponentBinSerializer__serializeArray (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.ComponentBinSerializer - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.ComponentBinSerializer._ComponentBinSerializer__serialize (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.SerializableBlockBuilder - **INHERITS** -> dossiers2.common.DossierBlockBuilders.IBlockBuilderWithRecordsLayout (Runtime class __bases__)
- dossiers2.common.DossierBlockBuilders.SerializableBlockBuilder - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.SerializableBlockBuilder.build (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders - **IMPORTS** -> weakref (Runtime module namespace reference)
- dossiers2.common.DossierBlockBuilders.range - **INHERITS** -> _abcoll.Sequence (Runtime class __bases__)
- dossiers2.common.DossierBlockBuilders.range - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.range.count (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.range - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.range.index (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.range - **DECLARES_PROPERTY** -> dossiers2.common.DossierBlockBuilders.range.stop (Runtime property descriptor)
- dossiers2.common.DossierBlockBuilders.range - **DECLARES_PROPERTY** -> dossiers2.common.DossierBlockBuilders.range.start (Runtime property descriptor)
- dossiers2.common.DossierBlockBuilders.range - **DECLARES_PROPERTY** -> dossiers2.common.DossierBlockBuilders.range.step (Runtime property descriptor)
- dossiers2.common.DossierBlockBuilders.range - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.range._newrange__getitem_slice (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.StaticSizeBlockBuilder - **INHERITS** -> dossiers2.common.DossierBlockBuilders.IBlockBuilderWithRecordsLayout (Runtime class __bases__)
- dossiers2.common.DossierBlockBuilders.StaticSizeBlockBuilder - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.StaticSizeBlockBuilder.build (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr - **INHERITS** -> dossiers2.common.DossierBlocks.DossierBlockDescrInterface (Runtime class __bases__)
- dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr.get (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr.keys (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr.pop (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr.iteritems (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr.iterkeys (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr.setdefault (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr.items (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr.clear (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr._DictDossierBlockDescr__unpack (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr.values (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr.expand (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr.itervalues (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr.updateDossierCompDescr (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.DictDossierBlockDescr.getChanges (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.DictBlockBuilder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dossiers2.common.DossierBlockBuilders.DictBlockBuilder - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.DictBlockBuilder.build (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders - **IMPORTS** -> typing (Runtime module namespace reference)
- dossiers2.common.DossierBlockBuilders.StaticDossierBlockDescr - **INHERITS** -> dossiers2.common.DossierBlocks.DossierBlockDescrInterface (Runtime class __bases__)
- dossiers2.common.DossierBlockBuilders.StaticDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.StaticDossierBlockDescr.clear (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.StaticDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.StaticDossierBlockDescr.get (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.StaticDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.StaticDossierBlockDescr._StaticDossierBlockDescr__getValuesForPacking (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.StaticDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.StaticDossierBlockDescr.updateDossierCompDescr (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.StaticDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.StaticDossierBlockDescr.expand (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.StaticDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.StaticDossierBlockDescr.getChanges (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.ListBlockBuilder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dossiers2.common.DossierBlockBuilders.ListBlockBuilder - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.ListBlockBuilder.build (Runtime class dictionary)
- dossiers2.common.DossierBlockBuilders.Iterable - **INHERITS** -> _abcoll.Iterable (Runtime class __bases__)
- dossiers2.common.DossierBlockBuilders.Iterable - **INHERITS** -> typing.Generic (Runtime class __bases__)
- dossiers2.common.DossierBlockBuilders.Iterable - **DECLARES_METHOD** -> dossiers2.common.DossierBlockBuilders.Iterable._gorg (Runtime class dictionary)