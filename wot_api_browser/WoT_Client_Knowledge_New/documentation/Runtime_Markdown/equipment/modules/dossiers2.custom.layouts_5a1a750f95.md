# dossiers2.custom.layouts

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/dossiers2.custom.layouts
- **Objects:** 134
- **Updated:** 2026-12-02 10:58:54

## Objects

### dossiers2.custom.layouts

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/dossiers2/custom/layouts.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 53, 
  "attribute_names": [
    "Any", 
    "BIT_STORAGES", 
    "BLOCK_SIZE_RECORD_FORMAT", 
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
    "VERSION_RECORD_FORMAT", 
    "absolute_import", 
    "accountDossierLayout", 
    "array", 
    "clanDossierLayout", 
    "clubDossierLayout", 
    "range", 
    "rated7x7DossierLayout", 
    "struct", 
    "tmanDossierLayout", 
    "typing", 
    "vehicleDossierLayout", 
    "viewitems", 
    "viewvalues", 
    "weakref", 
    "xrange", 
    "zip"
  ]
}

### dossiers2.custom.layouts.Any

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.custom.layouts.BLOCK_SIZE_RECORD_FORMAT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

H

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### dossiers2.custom.layouts.BinarySetDossierBlockBuilder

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

### dossiers2.custom.layouts.BinarySetDossierBlockBuilder._BinarySetDossierBlockBuilder__buildValueToPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, valueNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.BinarySetDossierBlockBuilder"
}

### dossiers2.custom.layouts.BinarySetDossierBlockBuilder.build

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.BinarySetDossierBlockBuilder"
}

### dossiers2.custom.layouts.BinarySetDossierBlockDescr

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

### dossiers2.custom.layouts.BinarySetDossierBlockDescr._BinarySetDossierBlockDescr__cleanEmptyBytes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.BinarySetDossierBlockDescr"
}

### dossiers2.custom.layouts.BinarySetDossierBlockDescr._BinarySetDossierBlockDescr__findSizeDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.BinarySetDossierBlockDescr"
}

### dossiers2.custom.layouts.BinarySetDossierBlockDescr._BinarySetDossierBlockDescr__toSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.BinarySetDossierBlockDescr"
}

### dossiers2.custom.layouts.BinarySetDossierBlockDescr._BinarySetDossierBlockDescr__unpack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, packedStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.BinarySetDossierBlockDescr"
}

### dossiers2.custom.layouts.BinarySetDossierBlockDescr.add

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.BinarySetDossierBlockDescr"
}

### dossiers2.custom.layouts.BinarySetDossierBlockDescr.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.BinarySetDossierBlockDescr"
}

### dossiers2.custom.layouts.BinarySetDossierBlockDescr.expand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.BinarySetDossierBlockDescr"
}

### dossiers2.custom.layouts.BinarySetDossierBlockDescr.getChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.BinarySetDossierBlockDescr"
}

### dossiers2.custom.layouts.BinarySetDossierBlockDescr.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.BinarySetDossierBlockDescr"
}

### dossiers2.custom.layouts.BinarySetDossierBlockDescr.updateDossierCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossierCompDescrArray, offset, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.BinarySetDossierBlockDescr"
}

### dossiers2.custom.layouts.Callable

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

### dossiers2.custom.layouts.Callable._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.Callable"
}

**Additional Topics:** Client-Server Communication, Python API and Object Model

### dossiers2.custom.layouts.ComponentBinSerializer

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

### dossiers2.custom.layouts.ComponentBinSerializer._ComponentBinSerializer__serialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, itemType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.ComponentBinSerializer"
}

**Additional Topics:** Entities and Components, User Interface

### dossiers2.custom.layouts.ComponentBinSerializer._ComponentBinSerializer__serializeArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, itemType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.ComponentBinSerializer"
}

**Additional Topics:** Entities and Components, User Interface

### dossiers2.custom.layouts.ComponentBinSerializer._ComponentBinSerializer__serializeCustomType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, obj)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.ComponentBinSerializer"
}

**Additional Topics:** Entities and Components, User Interface

### dossiers2.custom.layouts.ComponentBinSerializer._ComponentBinSerializer__serializeString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.ComponentBinSerializer"
}

**Additional Topics:** Entities and Components, User Interface

### dossiers2.custom.layouts.ComponentBinSerializer.serialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, target)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.ComponentBinSerializer"
}

**Additional Topics:** Entities and Components, User Interface

### dossiers2.custom.layouts.Dict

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

### dossiers2.custom.layouts.Dict._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.Dict"
}

### dossiers2.custom.layouts.DictBlockBuilder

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

### dossiers2.custom.layouts.DictBlockBuilder.build

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.DictBlockBuilder"
}

### dossiers2.custom.layouts.DictDossierBlockDescr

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

### dossiers2.custom.layouts.DictDossierBlockDescr._DictDossierBlockDescr__unpack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.DictDossierBlockDescr"
}

### dossiers2.custom.layouts.DictDossierBlockDescr.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.DictDossierBlockDescr"
}

### dossiers2.custom.layouts.DictDossierBlockDescr.expand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.DictDossierBlockDescr"
}

### dossiers2.custom.layouts.DictDossierBlockDescr.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.DictDossierBlockDescr"
}

### dossiers2.custom.layouts.DictDossierBlockDescr.getChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.DictDossierBlockDescr"
}

### dossiers2.custom.layouts.DictDossierBlockDescr.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.DictDossierBlockDescr"
}

### dossiers2.custom.layouts.DictDossierBlockDescr.iteritems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.DictDossierBlockDescr"
}

### dossiers2.custom.layouts.DictDossierBlockDescr.iterkeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.DictDossierBlockDescr"
}

### dossiers2.custom.layouts.DictDossierBlockDescr.itervalues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.DictDossierBlockDescr"
}

### dossiers2.custom.layouts.DictDossierBlockDescr.keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.DictDossierBlockDescr"
}

### dossiers2.custom.layouts.DictDossierBlockDescr.pop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.DictDossierBlockDescr"
}

### dossiers2.custom.layouts.DictDossierBlockDescr.setdefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, default)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.DictDossierBlockDescr"
}

### dossiers2.custom.layouts.DictDossierBlockDescr.updateDossierCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossierCompDescrArray, offset, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.DictDossierBlockDescr"
}

### dossiers2.custom.layouts.DictDossierBlockDescr.values

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.DictDossierBlockDescr"
}

### dossiers2.custom.layouts.DossierBlockDescrInterface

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

### dossiers2.custom.layouts.DossierBlockDescrInterface.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.DossierBlockDescrInterface"
}

### dossiers2.custom.layouts.DossierBlockDescrInterface.expand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.DossierBlockDescrInterface"
}

### dossiers2.custom.layouts.DossierBlockDescrInterface.getChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.DossierBlockDescrInterface"
}

### dossiers2.custom.layouts.DossierBlockDescrInterface.updateDossierCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossierCompDescrArray, offset, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.DossierBlockDescrInterface"
}

### dossiers2.custom.layouts.IBlockBuilderWithRecordsLayout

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

### dossiers2.custom.layouts.IBlockBuilderWithRecordsLayout.build

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.IBlockBuilderWithRecordsLayout"
}

### dossiers2.custom.layouts.Iterable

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

### dossiers2.custom.layouts.Iterable._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.Iterable"
}

### dossiers2.custom.layouts.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.custom.layouts.List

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

### dossiers2.custom.layouts.List._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.List"
}

### dossiers2.custom.layouts.ListBlockBuilder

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

### dossiers2.custom.layouts.ListBlockBuilder.build

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.ListBlockBuilder"
}

### dossiers2.custom.layouts.ListDossierBlockDescr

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

### dossiers2.custom.layouts.ListDossierBlockDescr._ListDossierBlockDescr__unpack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.ListDossierBlockDescr"
}

### dossiers2.custom.layouts.ListDossierBlockDescr.append

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.ListDossierBlockDescr"
}

### dossiers2.custom.layouts.ListDossierBlockDescr.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.ListDossierBlockDescr"
}

### dossiers2.custom.layouts.ListDossierBlockDescr.count

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.ListDossierBlockDescr"
}

### dossiers2.custom.layouts.ListDossierBlockDescr.expand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.ListDossierBlockDescr"
}

### dossiers2.custom.layouts.ListDossierBlockDescr.extend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.ListDossierBlockDescr"
}

### dossiers2.custom.layouts.ListDossierBlockDescr.getChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.ListDossierBlockDescr"
}

### dossiers2.custom.layouts.ListDossierBlockDescr.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.ListDossierBlockDescr"
}

### dossiers2.custom.layouts.ListDossierBlockDescr.updateDossierCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossierCompDescrArray, offset, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.ListDossierBlockDescr"
}

### dossiers2.custom.layouts.SerializableBlockBuilder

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

### dossiers2.custom.layouts.SerializableBlockBuilder.build

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.SerializableBlockBuilder"
}

### dossiers2.custom.layouts.SerializableBlockDescr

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

### dossiers2.custom.layouts.SerializableBlockDescr.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.SerializableBlockDescr"
}

### dossiers2.custom.layouts.SerializableBlockDescr.expand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.SerializableBlockDescr"
}

### dossiers2.custom.layouts.SerializableBlockDescr.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.SerializableBlockDescr"
}

### dossiers2.custom.layouts.SerializableBlockDescr.getChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.SerializableBlockDescr"
}

### dossiers2.custom.layouts.SerializableBlockDescr.updateDossierCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossierCompDescrArray, offset, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.SerializableBlockDescr"
}

### dossiers2.custom.layouts.SerializableComponent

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

### dossiers2.custom.layouts.SerializableComponent._SerializableComponent__eq

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other, ignoreFlags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.SerializableComponent"
}

**Additional Topics:** Entities and Components, User Interface

### dossiers2.custom.layouts.SerializableComponent._SerializableComponent__writeStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stream)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.SerializableComponent"
}

**Additional Topics:** Entities and Components, User Interface

### dossiers2.custom.layouts.SerializableComponent.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.SerializableComponent"
}

**Additional Topics:** Entities and Components, User Interface

### dossiers2.custom.layouts.SerializableComponent.isFilled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.SerializableComponent"
}

**Additional Topics:** Entities and Components, User Interface

### dossiers2.custom.layouts.SerializableComponent.to_dict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.SerializableComponent"
}

**Additional Topics:** Entities and Components, User Interface

### dossiers2.custom.layouts.SerializableComponent.weak_eq

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.SerializableComponent"
}

**Additional Topics:** Entities and Components, User Interface

### dossiers2.custom.layouts.SerializableComponentChildType

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface

### dossiers2.custom.layouts.StaticDossierBlockDescr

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

### dossiers2.custom.layouts.StaticDossierBlockDescr._StaticDossierBlockDescr__getValuesForPacking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.StaticDossierBlockDescr"
}

### dossiers2.custom.layouts.StaticDossierBlockDescr.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.StaticDossierBlockDescr"
}

### dossiers2.custom.layouts.StaticDossierBlockDescr.expand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.StaticDossierBlockDescr"
}

### dossiers2.custom.layouts.StaticDossierBlockDescr.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.StaticDossierBlockDescr"
}

### dossiers2.custom.layouts.StaticDossierBlockDescr.getChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.StaticDossierBlockDescr"
}

### dossiers2.custom.layouts.StaticDossierBlockDescr.updateDossierCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossierCompDescrArray, offset, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.StaticDossierBlockDescr"
}

### dossiers2.custom.layouts.StaticSizeBlockBuilder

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

### dossiers2.custom.layouts.StaticSizeBlockBuilder.build

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.StaticSizeBlockBuilder"
}

### dossiers2.custom.layouts.TYPE_BLOCK_BUILDER

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.custom.layouts.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### dossiers2.custom.layouts.Tuple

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

### dossiers2.custom.layouts.Tuple._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.Tuple"
}

### dossiers2.custom.layouts.Type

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

### dossiers2.custom.layouts.Type._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.Type"
}

### dossiers2.custom.layouts.Union

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.custom.layouts.VERSION_RECORD_FORMAT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

H

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### dossiers2.custom.layouts.array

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

### dossiers2.custom.layouts.array.append

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

append(x)

Append new value x to the end of the array.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.array"
}

### dossiers2.custom.layouts.array.buffer_info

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
  "owner_class": "dossiers2.custom.layouts.array"
}

**Additional Topics:** XML and Game Configuration

### dossiers2.custom.layouts.array.byteswap

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

byteswap()

Byteswap all items of the array.  If the items in the array are not 1, 2,
4, or 8 bytes in size, RuntimeError is raised.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.array"
}

### dossiers2.custom.layouts.array.count

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

count(x)

Return number of occurrences of x in the array.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.array"
}

### dossiers2.custom.layouts.array.extend

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

extend(array or iterable)

 Append items to the end of the array.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.array"
}

### dossiers2.custom.layouts.array.fromfile

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

fromfile(f, n)

Read n objects from the file object f and append them to the end of the
array.  Also called as read.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.array"
}

**Additional Topics:** Client-Server Communication

### dossiers2.custom.layouts.array.fromlist

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

fromlist(list)

Append items to array from list.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.array"
}

### dossiers2.custom.layouts.array.fromstring

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

fromstring(string)

Appends items from the string, interpreting it as an array of machine
values,as if it had been read from a file using the fromfile() method).

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.array"
}

### dossiers2.custom.layouts.array.fromunicode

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
  "owner_class": "dossiers2.custom.layouts.array"
}

**Additional Topics:** Localization and Text

### dossiers2.custom.layouts.array.index

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

index(x)

Return index of first occurrence of x in the array.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.array"
}

### dossiers2.custom.layouts.array.insert

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

insert(i,x)

Insert a new item x into the array before position i.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.array"
}

### dossiers2.custom.layouts.array.pop

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

pop([i])

Return the i-th element and delete it from the array. i defaults to -1.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.array"
}

### dossiers2.custom.layouts.array.read

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

fromfile(f, n)

Read n objects from the file object f and append them to the end of the
array.  Also called as read.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.array"
}

**Additional Topics:** Client-Server Communication

### dossiers2.custom.layouts.array.remove

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

remove(x)

Remove the first occurrence of x in the array.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.array"
}

### dossiers2.custom.layouts.array.reverse

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

reverse()

Reverse the order of the items in the array.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.array"
}

### dossiers2.custom.layouts.array.tofile

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tofile(f)

Write all items (as machine values) to the file object f.  Also called as
write.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.array"
}

**Additional Topics:** Client-Server Communication

### dossiers2.custom.layouts.array.tolist

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tolist() -> list

Convert array to an ordinary list with the same items.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.array"
}

### dossiers2.custom.layouts.array.tostring

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tostring() -> string

Convert the array to an array of machine values and return the string
representation.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.array"
}

### dossiers2.custom.layouts.array.tounicode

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
  "owner_class": "dossiers2.custom.layouts.array"
}

**Additional Topics:** Localization and Text

### dossiers2.custom.layouts.array.write

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tofile(f)

Write all items (as machine values) to the file object f.  Also called as
write.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.array"
}

**Additional Topics:** Client-Server Communication

### dossiers2.custom.layouts.range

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

### dossiers2.custom.layouts.range._newrange__getitem_slice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slce)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.range"
}

### dossiers2.custom.layouts.range.count

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.range"
}

### dossiers2.custom.layouts.range.index

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.range"
}

### dossiers2.custom.layouts.range.start

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dossiers2.custom.layouts.range"
}

### dossiers2.custom.layouts.range.step

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dossiers2.custom.layouts.range"
}

### dossiers2.custom.layouts.range.stop

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dossiers2.custom.layouts.range"
}

### dossiers2.custom.layouts.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### dossiers2.custom.layouts.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### dossiers2.custom.layouts.xrange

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

### dossiers2.custom.layouts.zip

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

### dossiers2.custom.layouts.zip.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.layouts.zip"
}

## Relationships

- dossiers2.custom.layouts.ListDossierBlockDescr - **INHERITS** -> dossiers2.common.DossierBlocks.DossierBlockDescrInterface (Runtime class __bases__)
- dossiers2.custom.layouts.ListDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.layouts.ListDossierBlockDescr.append (Runtime class dictionary)
- dossiers2.custom.layouts.ListDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.layouts.ListDossierBlockDescr.count (Runtime class dictionary)
- dossiers2.custom.layouts.ListDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.layouts.ListDossierBlockDescr.extend (Runtime class dictionary)
- dossiers2.custom.layouts.ListDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.layouts.ListDossierBlockDescr._ListDossierBlockDescr__unpack (Runtime class dictionary)
- dossiers2.custom.layouts.ListDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.layouts.ListDossierBlockDescr.remove (Runtime class dictionary)
- dossiers2.custom.layouts.ListDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.layouts.ListDossierBlockDescr.updateDossierCompDescr (Runtime class dictionary)
- dossiers2.custom.layouts.ListDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.layouts.ListDossierBlockDescr.expand (Runtime class dictionary)
- dossiers2.custom.layouts.ListDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.layouts.ListDossierBlockDescr.clear (Runtime class dictionary)
- dossiers2.custom.layouts.ListDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.layouts.ListDossierBlockDescr.getChanges (Runtime class dictionary)
- dossiers2.custom.layouts.xrange - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dossiers2.custom.layouts.DictBlockBuilder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dossiers2.custom.layouts.DictBlockBuilder - **DECLARES_METHOD** -> dossiers2.custom.layouts.DictBlockBuilder.build (Runtime class dictionary)
- dossiers2.custom.layouts.Dict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- dossiers2.custom.layouts.Dict - **INHERITS** -> typing.MutableMapping (Runtime class __bases__)
- dossiers2.custom.layouts.Dict - **DECLARES_METHOD** -> dossiers2.custom.layouts.Dict._gorg (Runtime class dictionary)
- dossiers2.custom.layouts.SerializableBlockDescr - **INHERITS** -> dossiers2.common.DossierBlocks.DossierBlockDescrInterface (Runtime class __bases__)
- dossiers2.custom.layouts.SerializableBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.layouts.SerializableBlockDescr.clear (Runtime class dictionary)
- dossiers2.custom.layouts.SerializableBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.layouts.SerializableBlockDescr.get (Runtime class dictionary)
- dossiers2.custom.layouts.SerializableBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.layouts.SerializableBlockDescr.updateDossierCompDescr (Runtime class dictionary)
- dossiers2.custom.layouts.SerializableBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.layouts.SerializableBlockDescr.expand (Runtime class dictionary)
- dossiers2.custom.layouts.SerializableBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.layouts.SerializableBlockDescr.getChanges (Runtime class dictionary)
- dossiers2.custom.layouts.array - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dossiers2.custom.layouts.array - **DECLARES_METHOD** -> dossiers2.custom.layouts.array.fromlist (Runtime class dictionary)
- dossiers2.custom.layouts.array - **DECLARES_METHOD** -> dossiers2.custom.layouts.array.tounicode (Runtime class dictionary)
- dossiers2.custom.layouts.array - **DECLARES_METHOD** -> dossiers2.custom.layouts.array.reverse (Runtime class dictionary)
- dossiers2.custom.layouts.array - **DECLARES_METHOD** -> dossiers2.custom.layouts.array.index (Runtime class dictionary)
- dossiers2.custom.layouts.array - **DECLARES_METHOD** -> dossiers2.custom.layouts.array.read (Runtime class dictionary)
- dossiers2.custom.layouts.array - **DECLARES_METHOD** -> dossiers2.custom.layouts.array.pop (Runtime class dictionary)
- dossiers2.custom.layouts.array - **DECLARES_METHOD** -> dossiers2.custom.layouts.array.tofile (Runtime class dictionary)
- dossiers2.custom.layouts.array - **DECLARES_METHOD** -> dossiers2.custom.layouts.array.tostring (Runtime class dictionary)
- dossiers2.custom.layouts.array - **DECLARES_METHOD** -> dossiers2.custom.layouts.array.remove (Runtime class dictionary)
- dossiers2.custom.layouts.array - **DECLARES_METHOD** -> dossiers2.custom.layouts.array.extend (Runtime class dictionary)
- dossiers2.custom.layouts.array - **DECLARES_METHOD** -> dossiers2.custom.layouts.array.fromunicode (Runtime class dictionary)
- dossiers2.custom.layouts.array - **DECLARES_METHOD** -> dossiers2.custom.layouts.array.append (Runtime class dictionary)
- dossiers2.custom.layouts.array - **DECLARES_METHOD** -> dossiers2.custom.layouts.array.count (Runtime class dictionary)
- dossiers2.custom.layouts.array - **DECLARES_METHOD** -> dossiers2.custom.layouts.array.buffer_info (Runtime class dictionary)
- dossiers2.custom.layouts.array - **DECLARES_METHOD** -> dossiers2.custom.layouts.array.fromstring (Runtime class dictionary)
- dossiers2.custom.layouts.array - **DECLARES_METHOD** -> dossiers2.custom.layouts.array.insert (Runtime class dictionary)
- dossiers2.custom.layouts.array - **DECLARES_METHOD** -> dossiers2.custom.layouts.array.write (Runtime class dictionary)
- dossiers2.custom.layouts.array - **DECLARES_METHOD** -> dossiers2.custom.layouts.array.tolist (Runtime class dictionary)
- dossiers2.custom.layouts.array - **DECLARES_METHOD** -> dossiers2.custom.layouts.array.byteswap (Runtime class dictionary)
- dossiers2.custom.layouts.array - **DECLARES_METHOD** -> dossiers2.custom.layouts.array.fromfile (Runtime class dictionary)
- dossiers2.custom.layouts.Type - **INHERITS** -> typing.Generic (Runtime class __bases__)
- dossiers2.custom.layouts.Type - **DECLARES_METHOD** -> dossiers2.custom.layouts.Type._gorg (Runtime class dictionary)
- dossiers2.custom.layouts.SerializableComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dossiers2.custom.layouts.SerializableComponent - **DECLARES_METHOD** -> dossiers2.custom.layouts.SerializableComponent.weak_eq (Runtime class dictionary)
- dossiers2.custom.layouts.SerializableComponent - **DECLARES_METHOD** -> dossiers2.custom.layouts.SerializableComponent.to_dict (Runtime class dictionary)
- dossiers2.custom.layouts.SerializableComponent - **DECLARES_METHOD** -> dossiers2.custom.layouts.SerializableComponent._SerializableComponent__writeStr (Runtime class dictionary)
- dossiers2.custom.layouts.SerializableComponent - **DECLARES_METHOD** -> dossiers2.custom.layouts.SerializableComponent.isFilled (Runtime class dictionary)
- dossiers2.custom.layouts.SerializableComponent - **DECLARES_METHOD** -> dossiers2.custom.layouts.SerializableComponent.copy (Runtime class dictionary)
- dossiers2.custom.layouts.SerializableComponent - **DECLARES_METHOD** -> dossiers2.custom.layouts.SerializableComponent._SerializableComponent__eq (Runtime class dictionary)
- dossiers2.custom.layouts.DossierBlockDescrInterface - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dossiers2.custom.layouts.DossierBlockDescrInterface - **DECLARES_METHOD** -> dossiers2.custom.layouts.DossierBlockDescrInterface.updateDossierCompDescr (Runtime class dictionary)
- dossiers2.custom.layouts.DossierBlockDescrInterface - **DECLARES_METHOD** -> dossiers2.custom.layouts.DossierBlockDescrInterface.getChanges (Runtime class dictionary)
- dossiers2.custom.layouts.DossierBlockDescrInterface - **DECLARES_METHOD** -> dossiers2.custom.layouts.DossierBlockDescrInterface.clear (Runtime class dictionary)
- dossiers2.custom.layouts.DossierBlockDescrInterface - **DECLARES_METHOD** -> dossiers2.custom.layouts.DossierBlockDescrInterface.expand (Runtime class dictionary)
- dossiers2.custom.layouts - **IMPORTS** -> struct (Runtime module namespace reference)
- dossiers2.custom.layouts.zip - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dossiers2.custom.layouts.zip - **DECLARES_METHOD** -> dossiers2.custom.layouts.zip.next (Runtime class dictionary)
- dossiers2.custom.layouts.Callable - **INHERITS** -> _abcoll.Callable (Runtime class __bases__)
- dossiers2.custom.layouts.Callable - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dossiers2.custom.layouts.Callable - **DECLARES_METHOD** -> dossiers2.custom.layouts.Callable._gorg (Runtime class dictionary)
- dossiers2.custom.layouts.SerializableBlockBuilder - **INHERITS** -> dossiers2.common.DossierBlockBuilders.IBlockBuilderWithRecordsLayout (Runtime class __bases__)
- dossiers2.custom.layouts.SerializableBlockBuilder - **DECLARES_METHOD** -> dossiers2.custom.layouts.SerializableBlockBuilder.build (Runtime class dictionary)
- dossiers2.custom.layouts - **IMPORTS** -> typing (Runtime module namespace reference)
- dossiers2.custom.layouts.BinarySetDossierBlockBuilder - **INHERITS** -> dossiers2.common.DossierBlockBuilders.IBlockBuilderWithRecordsLayout (Runtime class __bases__)
- dossiers2.custom.layouts.BinarySetDossierBlockBuilder - **DECLARES_METHOD** -> dossiers2.custom.layouts.BinarySetDossierBlockBuilder.build (Runtime class dictionary)
- dossiers2.custom.layouts.BinarySetDossierBlockBuilder - **DECLARES_METHOD** -> dossiers2.custom.layouts.BinarySetDossierBlockBuilder._BinarySetDossierBlockBuilder__buildValueToPosition (Runtime class dictionary)
- dossiers2.custom.layouts.ListBlockBuilder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dossiers2.custom.layouts.ListBlockBuilder - **DECLARES_METHOD** -> dossiers2.custom.layouts.ListBlockBuilder.build (Runtime class dictionary)
- dossiers2.custom.layouts.DictDossierBlockDescr - **INHERITS** -> dossiers2.common.DossierBlocks.DossierBlockDescrInterface (Runtime class __bases__)
- dossiers2.custom.layouts.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.layouts.DictDossierBlockDescr.get (Runtime class dictionary)
- dossiers2.custom.layouts.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.layouts.DictDossierBlockDescr.keys (Runtime class dictionary)
- dossiers2.custom.layouts.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.layouts.DictDossierBlockDescr.pop (Runtime class dictionary)
- dossiers2.custom.layouts.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.layouts.DictDossierBlockDescr.iteritems (Runtime class dictionary)
- dossiers2.custom.layouts.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.layouts.DictDossierBlockDescr.iterkeys (Runtime class dictionary)
- dossiers2.custom.layouts.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.layouts.DictDossierBlockDescr.setdefault (Runtime class dictionary)
- dossiers2.custom.layouts.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.layouts.DictDossierBlockDescr.items (Runtime class dictionary)
- dossiers2.custom.layouts.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.layouts.DictDossierBlockDescr.clear (Runtime class dictionary)
- dossiers2.custom.layouts.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.layouts.DictDossierBlockDescr._DictDossierBlockDescr__unpack (Runtime class dictionary)
- dossiers2.custom.layouts.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.layouts.DictDossierBlockDescr.values (Runtime class dictionary)
- dossiers2.custom.layouts.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.layouts.DictDossierBlockDescr.expand (Runtime class dictionary)
- dossiers2.custom.layouts.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.layouts.DictDossierBlockDescr.itervalues (Runtime class dictionary)
- dossiers2.custom.layouts.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.layouts.DictDossierBlockDescr.updateDossierCompDescr (Runtime class dictionary)
- dossiers2.custom.layouts.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.layouts.DictDossierBlockDescr.getChanges (Runtime class dictionary)
- dossiers2.custom.layouts.List - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- dossiers2.custom.layouts.List - **INHERITS** -> typing.MutableSequence (Runtime class __bases__)
- dossiers2.custom.layouts.List - **DECLARES_METHOD** -> dossiers2.custom.layouts.List._gorg (Runtime class dictionary)
- dossiers2.custom.layouts.IBlockBuilderWithRecordsLayout - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dossiers2.custom.layouts.IBlockBuilderWithRecordsLayout - **DECLARES_METHOD** -> dossiers2.custom.layouts.IBlockBuilderWithRecordsLayout.build (Runtime class dictionary)
- dossiers2.custom.layouts.BinarySetDossierBlockDescr - **INHERITS** -> dossiers2.common.DossierBlocks.DossierBlockDescrInterface (Runtime class __bases__)
- dossiers2.custom.layouts.BinarySetDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.layouts.BinarySetDossierBlockDescr.expand (Runtime class dictionary)
- dossiers2.custom.layouts.BinarySetDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.layouts.BinarySetDossierBlockDescr._BinarySetDossierBlockDescr__unpack (Runtime class dictionary)
- dossiers2.custom.layouts.BinarySetDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.layouts.BinarySetDossierBlockDescr._BinarySetDossierBlockDescr__cleanEmptyBytes (Runtime class dictionary)
- dossiers2.custom.layouts.BinarySetDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.layouts.BinarySetDossierBlockDescr._BinarySetDossierBlockDescr__toSet (Runtime class dictionary)
- dossiers2.custom.layouts.BinarySetDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.layouts.BinarySetDossierBlockDescr._BinarySetDossierBlockDescr__findSizeDiff (Runtime class dictionary)
- dossiers2.custom.layouts.BinarySetDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.layouts.BinarySetDossierBlockDescr.clear (Runtime class dictionary)
- dossiers2.custom.layouts.BinarySetDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.layouts.BinarySetDossierBlockDescr.remove (Runtime class dictionary)
- dossiers2.custom.layouts.BinarySetDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.layouts.BinarySetDossierBlockDescr.add (Runtime class dictionary)
- dossiers2.custom.layouts.BinarySetDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.layouts.BinarySetDossierBlockDescr.updateDossierCompDescr (Runtime class dictionary)
- dossiers2.custom.layouts.BinarySetDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.layouts.BinarySetDossierBlockDescr.getChanges (Runtime class dictionary)
- dossiers2.custom.layouts.ComponentBinSerializer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dossiers2.custom.layouts.ComponentBinSerializer - **DECLARES_METHOD** -> dossiers2.custom.layouts.ComponentBinSerializer.serialize (Runtime class dictionary)
- dossiers2.custom.layouts.ComponentBinSerializer - **DECLARES_METHOD** -> dossiers2.custom.layouts.ComponentBinSerializer._ComponentBinSerializer__serializeString (Runtime class dictionary)
- dossiers2.custom.layouts.ComponentBinSerializer - **DECLARES_METHOD** -> dossiers2.custom.layouts.ComponentBinSerializer._ComponentBinSerializer__serializeCustomType (Runtime class dictionary)
- dossiers2.custom.layouts.ComponentBinSerializer - **DECLARES_METHOD** -> dossiers2.custom.layouts.ComponentBinSerializer._ComponentBinSerializer__serializeArray (Runtime class dictionary)
- dossiers2.custom.layouts.ComponentBinSerializer - **DECLARES_METHOD** -> dossiers2.custom.layouts.ComponentBinSerializer._ComponentBinSerializer__serialize (Runtime class dictionary)
- dossiers2.custom.layouts.Tuple - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- dossiers2.custom.layouts.Tuple - **DECLARES_METHOD** -> dossiers2.custom.layouts.Tuple._gorg (Runtime class dictionary)
- dossiers2.custom.layouts - **IMPORTS** -> weakref (Runtime module namespace reference)
- dossiers2.custom.layouts.range - **INHERITS** -> _abcoll.Sequence (Runtime class __bases__)
- dossiers2.custom.layouts.range - **DECLARES_METHOD** -> dossiers2.custom.layouts.range.count (Runtime class dictionary)
- dossiers2.custom.layouts.range - **DECLARES_METHOD** -> dossiers2.custom.layouts.range.index (Runtime class dictionary)
- dossiers2.custom.layouts.range - **DECLARES_PROPERTY** -> dossiers2.custom.layouts.range.stop (Runtime property descriptor)
- dossiers2.custom.layouts.range - **DECLARES_PROPERTY** -> dossiers2.custom.layouts.range.start (Runtime property descriptor)
- dossiers2.custom.layouts.range - **DECLARES_PROPERTY** -> dossiers2.custom.layouts.range.step (Runtime property descriptor)
- dossiers2.custom.layouts.range - **DECLARES_METHOD** -> dossiers2.custom.layouts.range._newrange__getitem_slice (Runtime class dictionary)
- dossiers2.custom.layouts.StaticSizeBlockBuilder - **INHERITS** -> dossiers2.common.DossierBlockBuilders.IBlockBuilderWithRecordsLayout (Runtime class __bases__)
- dossiers2.custom.layouts.StaticSizeBlockBuilder - **DECLARES_METHOD** -> dossiers2.custom.layouts.StaticSizeBlockBuilder.build (Runtime class dictionary)
- dossiers2.custom.layouts.StaticDossierBlockDescr - **INHERITS** -> dossiers2.common.DossierBlocks.DossierBlockDescrInterface (Runtime class __bases__)
- dossiers2.custom.layouts.StaticDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.layouts.StaticDossierBlockDescr.clear (Runtime class dictionary)
- dossiers2.custom.layouts.StaticDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.layouts.StaticDossierBlockDescr.get (Runtime class dictionary)
- dossiers2.custom.layouts.StaticDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.layouts.StaticDossierBlockDescr._StaticDossierBlockDescr__getValuesForPacking (Runtime class dictionary)
- dossiers2.custom.layouts.StaticDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.layouts.StaticDossierBlockDescr.updateDossierCompDescr (Runtime class dictionary)
- dossiers2.custom.layouts.StaticDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.layouts.StaticDossierBlockDescr.expand (Runtime class dictionary)
- dossiers2.custom.layouts.StaticDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.layouts.StaticDossierBlockDescr.getChanges (Runtime class dictionary)
- dossiers2.custom.layouts.Iterable - **INHERITS** -> _abcoll.Iterable (Runtime class __bases__)
- dossiers2.custom.layouts.Iterable - **INHERITS** -> typing.Generic (Runtime class __bases__)
- dossiers2.custom.layouts.Iterable - **DECLARES_METHOD** -> dossiers2.custom.layouts.Iterable._gorg (Runtime class dictionary)