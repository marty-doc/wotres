# dossiers2.common.DossierBlocks

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/dossiers2.common.DossierBlocks
- **Objects:** 116
- **Updated:** 2026-12-02 10:58:52

## Objects

### dossiers2.common.DossierBlocks

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/dossiers2/common/DossierBlocks.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "Any", 
    "BinarySetDossierBlockDescr", 
    "Callable", 
    "ComponentBinSerializer", 
    "Dict", 
    "DictDossierBlockDescr", 
    "DossierBlockDescrInterface", 
    "Iterable", 
    "LOG_ERROR", 
    "ListDossierBlockDescr", 
    "SerializableBlockDescr", 
    "SerializableComponent", 
    "SerializableComponentChildType", 
    "StaticDossierBlockDescr", 
    "TYPE_CHECKING", 
    "Tuple", 
    "Type", 
    "_callEventHandlers", 
    "absolute_import", 
    "array", 
    "range", 
    "struct", 
    "viewitems", 
    "viewvalues", 
    "weakref", 
    "xrange", 
    "zip"
  ]
}

### dossiers2.common.DossierBlocks.Any

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.common.DossierBlocks.BinarySetDossierBlockDescr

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

### dossiers2.common.DossierBlocks.BinarySetDossierBlockDescr._BinarySetDossierBlockDescr__cleanEmptyBytes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.BinarySetDossierBlockDescr"
}

### dossiers2.common.DossierBlocks.BinarySetDossierBlockDescr._BinarySetDossierBlockDescr__findSizeDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.BinarySetDossierBlockDescr"
}

### dossiers2.common.DossierBlocks.BinarySetDossierBlockDescr._BinarySetDossierBlockDescr__toSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.BinarySetDossierBlockDescr"
}

### dossiers2.common.DossierBlocks.BinarySetDossierBlockDescr._BinarySetDossierBlockDescr__unpack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, packedStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.BinarySetDossierBlockDescr"
}

### dossiers2.common.DossierBlocks.BinarySetDossierBlockDescr.add

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.BinarySetDossierBlockDescr"
}

### dossiers2.common.DossierBlocks.BinarySetDossierBlockDescr.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.BinarySetDossierBlockDescr"
}

### dossiers2.common.DossierBlocks.BinarySetDossierBlockDescr.expand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.BinarySetDossierBlockDescr"
}

### dossiers2.common.DossierBlocks.BinarySetDossierBlockDescr.getChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.BinarySetDossierBlockDescr"
}

### dossiers2.common.DossierBlocks.BinarySetDossierBlockDescr.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.BinarySetDossierBlockDescr"
}

### dossiers2.common.DossierBlocks.BinarySetDossierBlockDescr.updateDossierCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossierCompDescrArray, offset, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.BinarySetDossierBlockDescr"
}

### dossiers2.common.DossierBlocks.Callable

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

### dossiers2.common.DossierBlocks.Callable._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.Callable"
}

**Additional Topics:** Client-Server Communication, Python API and Object Model

### dossiers2.common.DossierBlocks.ComponentBinSerializer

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

### dossiers2.common.DossierBlocks.ComponentBinSerializer._ComponentBinSerializer__serialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, itemType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.ComponentBinSerializer"
}

**Additional Topics:** Entities and Components, User Interface

### dossiers2.common.DossierBlocks.ComponentBinSerializer._ComponentBinSerializer__serializeArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, itemType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.ComponentBinSerializer"
}

**Additional Topics:** Entities and Components, User Interface

### dossiers2.common.DossierBlocks.ComponentBinSerializer._ComponentBinSerializer__serializeCustomType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, obj)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.ComponentBinSerializer"
}

**Additional Topics:** Entities and Components, User Interface

### dossiers2.common.DossierBlocks.ComponentBinSerializer._ComponentBinSerializer__serializeString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.ComponentBinSerializer"
}

**Additional Topics:** Entities and Components, User Interface

### dossiers2.common.DossierBlocks.ComponentBinSerializer.serialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, target)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.ComponentBinSerializer"
}

**Additional Topics:** Entities and Components, User Interface

### dossiers2.common.DossierBlocks.Dict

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

### dossiers2.common.DossierBlocks.Dict._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.Dict"
}

### dossiers2.common.DossierBlocks.DictDossierBlockDescr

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

### dossiers2.common.DossierBlocks.DictDossierBlockDescr._DictDossierBlockDescr__unpack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.DictDossierBlockDescr"
}

### dossiers2.common.DossierBlocks.DictDossierBlockDescr.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.DictDossierBlockDescr"
}

### dossiers2.common.DossierBlocks.DictDossierBlockDescr.expand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.DictDossierBlockDescr"
}

### dossiers2.common.DossierBlocks.DictDossierBlockDescr.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.DictDossierBlockDescr"
}

### dossiers2.common.DossierBlocks.DictDossierBlockDescr.getChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.DictDossierBlockDescr"
}

### dossiers2.common.DossierBlocks.DictDossierBlockDescr.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.DictDossierBlockDescr"
}

### dossiers2.common.DossierBlocks.DictDossierBlockDescr.iteritems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.DictDossierBlockDescr"
}

### dossiers2.common.DossierBlocks.DictDossierBlockDescr.iterkeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.DictDossierBlockDescr"
}

### dossiers2.common.DossierBlocks.DictDossierBlockDescr.itervalues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.DictDossierBlockDescr"
}

### dossiers2.common.DossierBlocks.DictDossierBlockDescr.keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.DictDossierBlockDescr"
}

### dossiers2.common.DossierBlocks.DictDossierBlockDescr.pop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.DictDossierBlockDescr"
}

### dossiers2.common.DossierBlocks.DictDossierBlockDescr.setdefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, default)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.DictDossierBlockDescr"
}

### dossiers2.common.DossierBlocks.DictDossierBlockDescr.updateDossierCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossierCompDescrArray, offset, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.DictDossierBlockDescr"
}

### dossiers2.common.DossierBlocks.DictDossierBlockDescr.values

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.DictDossierBlockDescr"
}

### dossiers2.common.DossierBlocks.DossierBlockDescrInterface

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

### dossiers2.common.DossierBlocks.DossierBlockDescrInterface.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.DossierBlockDescrInterface"
}

### dossiers2.common.DossierBlocks.DossierBlockDescrInterface.expand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.DossierBlockDescrInterface"
}

### dossiers2.common.DossierBlocks.DossierBlockDescrInterface.getChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.DossierBlockDescrInterface"
}

### dossiers2.common.DossierBlocks.DossierBlockDescrInterface.updateDossierCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossierCompDescrArray, offset, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.DossierBlockDescrInterface"
}

### dossiers2.common.DossierBlocks.Iterable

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

### dossiers2.common.DossierBlocks.Iterable._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.Iterable"
}

### dossiers2.common.DossierBlocks.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.common.DossierBlocks.ListDossierBlockDescr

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

### dossiers2.common.DossierBlocks.ListDossierBlockDescr._ListDossierBlockDescr__unpack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.ListDossierBlockDescr"
}

### dossiers2.common.DossierBlocks.ListDossierBlockDescr.append

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.ListDossierBlockDescr"
}

### dossiers2.common.DossierBlocks.ListDossierBlockDescr.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.ListDossierBlockDescr"
}

### dossiers2.common.DossierBlocks.ListDossierBlockDescr.count

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.ListDossierBlockDescr"
}

### dossiers2.common.DossierBlocks.ListDossierBlockDescr.expand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.ListDossierBlockDescr"
}

### dossiers2.common.DossierBlocks.ListDossierBlockDescr.extend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.ListDossierBlockDescr"
}

### dossiers2.common.DossierBlocks.ListDossierBlockDescr.getChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.ListDossierBlockDescr"
}

### dossiers2.common.DossierBlocks.ListDossierBlockDescr.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.ListDossierBlockDescr"
}

### dossiers2.common.DossierBlocks.ListDossierBlockDescr.updateDossierCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossierCompDescrArray, offset, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.ListDossierBlockDescr"
}

### dossiers2.common.DossierBlocks.SerializableBlockDescr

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

### dossiers2.common.DossierBlocks.SerializableBlockDescr.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.SerializableBlockDescr"
}

### dossiers2.common.DossierBlocks.SerializableBlockDescr.expand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.SerializableBlockDescr"
}

### dossiers2.common.DossierBlocks.SerializableBlockDescr.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.SerializableBlockDescr"
}

### dossiers2.common.DossierBlocks.SerializableBlockDescr.getChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.SerializableBlockDescr"
}

### dossiers2.common.DossierBlocks.SerializableBlockDescr.updateDossierCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossierCompDescrArray, offset, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.SerializableBlockDescr"
}

### dossiers2.common.DossierBlocks.SerializableComponent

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

### dossiers2.common.DossierBlocks.SerializableComponent._SerializableComponent__eq

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other, ignoreFlags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.SerializableComponent"
}

**Additional Topics:** Entities and Components, User Interface

### dossiers2.common.DossierBlocks.SerializableComponent._SerializableComponent__writeStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stream)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.SerializableComponent"
}

**Additional Topics:** Entities and Components, User Interface

### dossiers2.common.DossierBlocks.SerializableComponent.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.SerializableComponent"
}

**Additional Topics:** Entities and Components, User Interface

### dossiers2.common.DossierBlocks.SerializableComponent.isFilled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.SerializableComponent"
}

**Additional Topics:** Entities and Components, User Interface

### dossiers2.common.DossierBlocks.SerializableComponent.to_dict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.SerializableComponent"
}

**Additional Topics:** Entities and Components, User Interface

### dossiers2.common.DossierBlocks.SerializableComponent.weak_eq

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.SerializableComponent"
}

**Additional Topics:** Entities and Components, User Interface

### dossiers2.common.DossierBlocks.SerializableComponentChildType

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface

### dossiers2.common.DossierBlocks.StaticDossierBlockDescr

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

### dossiers2.common.DossierBlocks.StaticDossierBlockDescr._StaticDossierBlockDescr__getValuesForPacking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.StaticDossierBlockDescr"
}

### dossiers2.common.DossierBlocks.StaticDossierBlockDescr.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.StaticDossierBlockDescr"
}

### dossiers2.common.DossierBlocks.StaticDossierBlockDescr.expand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.StaticDossierBlockDescr"
}

### dossiers2.common.DossierBlocks.StaticDossierBlockDescr.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.StaticDossierBlockDescr"
}

### dossiers2.common.DossierBlocks.StaticDossierBlockDescr.getChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.StaticDossierBlockDescr"
}

### dossiers2.common.DossierBlocks.StaticDossierBlockDescr.updateDossierCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossierCompDescrArray, offset, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.StaticDossierBlockDescr"
}

### dossiers2.common.DossierBlocks.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### dossiers2.common.DossierBlocks.Tuple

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

### dossiers2.common.DossierBlocks.Tuple._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.Tuple"
}

### dossiers2.common.DossierBlocks.Type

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

### dossiers2.common.DossierBlocks.Type._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.Type"
}

### dossiers2.common.DossierBlocks._callEventHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventsEnabled, handlers, dossierDescr, dossierBlockDescr, args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Client-Server Communication

### dossiers2.common.DossierBlocks.array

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

### dossiers2.common.DossierBlocks.array.append

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

append(x)

Append new value x to the end of the array.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.array"
}

### dossiers2.common.DossierBlocks.array.buffer_info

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
  "owner_class": "dossiers2.common.DossierBlocks.array"
}

**Additional Topics:** XML and Game Configuration

### dossiers2.common.DossierBlocks.array.byteswap

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

byteswap()

Byteswap all items of the array.  If the items in the array are not 1, 2,
4, or 8 bytes in size, RuntimeError is raised.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.array"
}

### dossiers2.common.DossierBlocks.array.count

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

count(x)

Return number of occurrences of x in the array.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.array"
}

### dossiers2.common.DossierBlocks.array.extend

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

extend(array or iterable)

 Append items to the end of the array.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.array"
}

### dossiers2.common.DossierBlocks.array.fromfile

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

fromfile(f, n)

Read n objects from the file object f and append them to the end of the
array.  Also called as read.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.array"
}

**Additional Topics:** Client-Server Communication

### dossiers2.common.DossierBlocks.array.fromlist

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

fromlist(list)

Append items to array from list.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.array"
}

### dossiers2.common.DossierBlocks.array.fromstring

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

fromstring(string)

Appends items from the string, interpreting it as an array of machine
values,as if it had been read from a file using the fromfile() method).

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.array"
}

### dossiers2.common.DossierBlocks.array.fromunicode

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
  "owner_class": "dossiers2.common.DossierBlocks.array"
}

**Additional Topics:** Localization and Text

### dossiers2.common.DossierBlocks.array.index

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

index(x)

Return index of first occurrence of x in the array.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.array"
}

### dossiers2.common.DossierBlocks.array.insert

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

insert(i,x)

Insert a new item x into the array before position i.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.array"
}

### dossiers2.common.DossierBlocks.array.pop

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

pop([i])

Return the i-th element and delete it from the array. i defaults to -1.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.array"
}

### dossiers2.common.DossierBlocks.array.read

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

fromfile(f, n)

Read n objects from the file object f and append them to the end of the
array.  Also called as read.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.array"
}

**Additional Topics:** Client-Server Communication

### dossiers2.common.DossierBlocks.array.remove

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

remove(x)

Remove the first occurrence of x in the array.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.array"
}

### dossiers2.common.DossierBlocks.array.reverse

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

reverse()

Reverse the order of the items in the array.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.array"
}

### dossiers2.common.DossierBlocks.array.tofile

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tofile(f)

Write all items (as machine values) to the file object f.  Also called as
write.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.array"
}

**Additional Topics:** Client-Server Communication

### dossiers2.common.DossierBlocks.array.tolist

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tolist() -> list

Convert array to an ordinary list with the same items.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.array"
}

### dossiers2.common.DossierBlocks.array.tostring

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tostring() -> string

Convert the array to an array of machine values and return the string
representation.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.array"
}

### dossiers2.common.DossierBlocks.array.tounicode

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
  "owner_class": "dossiers2.common.DossierBlocks.array"
}

**Additional Topics:** Localization and Text

### dossiers2.common.DossierBlocks.array.write

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tofile(f)

Write all items (as machine values) to the file object f.  Also called as
write.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.array"
}

**Additional Topics:** Client-Server Communication

### dossiers2.common.DossierBlocks.range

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

### dossiers2.common.DossierBlocks.range._newrange__getitem_slice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slce)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.range"
}

### dossiers2.common.DossierBlocks.range.count

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.range"
}

### dossiers2.common.DossierBlocks.range.index

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.range"
}

### dossiers2.common.DossierBlocks.range.start

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dossiers2.common.DossierBlocks.range"
}

### dossiers2.common.DossierBlocks.range.step

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dossiers2.common.DossierBlocks.range"
}

### dossiers2.common.DossierBlocks.range.stop

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dossiers2.common.DossierBlocks.range"
}

### dossiers2.common.DossierBlocks.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### dossiers2.common.DossierBlocks.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### dossiers2.common.DossierBlocks.xrange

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

### dossiers2.common.DossierBlocks.zip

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

### dossiers2.common.DossierBlocks.zip.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBlocks.zip"
}

## Relationships

- dossiers2.common.DossierBlocks.BinarySetDossierBlockDescr - **INHERITS** -> dossiers2.common.DossierBlocks.DossierBlockDescrInterface (Runtime class __bases__)
- dossiers2.common.DossierBlocks.BinarySetDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.BinarySetDossierBlockDescr.expand (Runtime class dictionary)
- dossiers2.common.DossierBlocks.BinarySetDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.BinarySetDossierBlockDescr._BinarySetDossierBlockDescr__unpack (Runtime class dictionary)
- dossiers2.common.DossierBlocks.BinarySetDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.BinarySetDossierBlockDescr._BinarySetDossierBlockDescr__cleanEmptyBytes (Runtime class dictionary)
- dossiers2.common.DossierBlocks.BinarySetDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.BinarySetDossierBlockDescr._BinarySetDossierBlockDescr__toSet (Runtime class dictionary)
- dossiers2.common.DossierBlocks.BinarySetDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.BinarySetDossierBlockDescr._BinarySetDossierBlockDescr__findSizeDiff (Runtime class dictionary)
- dossiers2.common.DossierBlocks.BinarySetDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.BinarySetDossierBlockDescr.clear (Runtime class dictionary)
- dossiers2.common.DossierBlocks.BinarySetDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.BinarySetDossierBlockDescr.remove (Runtime class dictionary)
- dossiers2.common.DossierBlocks.BinarySetDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.BinarySetDossierBlockDescr.add (Runtime class dictionary)
- dossiers2.common.DossierBlocks.BinarySetDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.BinarySetDossierBlockDescr.updateDossierCompDescr (Runtime class dictionary)
- dossiers2.common.DossierBlocks.BinarySetDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.BinarySetDossierBlockDescr.getChanges (Runtime class dictionary)
- dossiers2.common.DossierBlocks.ListDossierBlockDescr - **INHERITS** -> dossiers2.common.DossierBlocks.DossierBlockDescrInterface (Runtime class __bases__)
- dossiers2.common.DossierBlocks.ListDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.ListDossierBlockDescr.append (Runtime class dictionary)
- dossiers2.common.DossierBlocks.ListDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.ListDossierBlockDescr.count (Runtime class dictionary)
- dossiers2.common.DossierBlocks.ListDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.ListDossierBlockDescr.extend (Runtime class dictionary)
- dossiers2.common.DossierBlocks.ListDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.ListDossierBlockDescr._ListDossierBlockDescr__unpack (Runtime class dictionary)
- dossiers2.common.DossierBlocks.ListDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.ListDossierBlockDescr.remove (Runtime class dictionary)
- dossiers2.common.DossierBlocks.ListDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.ListDossierBlockDescr.updateDossierCompDescr (Runtime class dictionary)
- dossiers2.common.DossierBlocks.ListDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.ListDossierBlockDescr.expand (Runtime class dictionary)
- dossiers2.common.DossierBlocks.ListDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.ListDossierBlockDescr.clear (Runtime class dictionary)
- dossiers2.common.DossierBlocks.ListDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.ListDossierBlockDescr.getChanges (Runtime class dictionary)
- dossiers2.common.DossierBlocks.xrange - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dossiers2.common.DossierBlocks.DictDossierBlockDescr - **INHERITS** -> dossiers2.common.DossierBlocks.DossierBlockDescrInterface (Runtime class __bases__)
- dossiers2.common.DossierBlocks.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.DictDossierBlockDescr.get (Runtime class dictionary)
- dossiers2.common.DossierBlocks.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.DictDossierBlockDescr.keys (Runtime class dictionary)
- dossiers2.common.DossierBlocks.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.DictDossierBlockDescr.pop (Runtime class dictionary)
- dossiers2.common.DossierBlocks.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.DictDossierBlockDescr.iteritems (Runtime class dictionary)
- dossiers2.common.DossierBlocks.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.DictDossierBlockDescr.iterkeys (Runtime class dictionary)
- dossiers2.common.DossierBlocks.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.DictDossierBlockDescr.setdefault (Runtime class dictionary)
- dossiers2.common.DossierBlocks.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.DictDossierBlockDescr.items (Runtime class dictionary)
- dossiers2.common.DossierBlocks.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.DictDossierBlockDescr.clear (Runtime class dictionary)
- dossiers2.common.DossierBlocks.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.DictDossierBlockDescr._DictDossierBlockDescr__unpack (Runtime class dictionary)
- dossiers2.common.DossierBlocks.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.DictDossierBlockDescr.values (Runtime class dictionary)
- dossiers2.common.DossierBlocks.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.DictDossierBlockDescr.expand (Runtime class dictionary)
- dossiers2.common.DossierBlocks.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.DictDossierBlockDescr.itervalues (Runtime class dictionary)
- dossiers2.common.DossierBlocks.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.DictDossierBlockDescr.updateDossierCompDescr (Runtime class dictionary)
- dossiers2.common.DossierBlocks.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.DictDossierBlockDescr.getChanges (Runtime class dictionary)
- dossiers2.common.DossierBlocks.Dict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- dossiers2.common.DossierBlocks.Dict - **INHERITS** -> typing.MutableMapping (Runtime class __bases__)
- dossiers2.common.DossierBlocks.Dict - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.Dict._gorg (Runtime class dictionary)
- dossiers2.common.DossierBlocks.SerializableBlockDescr - **INHERITS** -> dossiers2.common.DossierBlocks.DossierBlockDescrInterface (Runtime class __bases__)
- dossiers2.common.DossierBlocks.SerializableBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.SerializableBlockDescr.clear (Runtime class dictionary)
- dossiers2.common.DossierBlocks.SerializableBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.SerializableBlockDescr.get (Runtime class dictionary)
- dossiers2.common.DossierBlocks.SerializableBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.SerializableBlockDescr.updateDossierCompDescr (Runtime class dictionary)
- dossiers2.common.DossierBlocks.SerializableBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.SerializableBlockDescr.expand (Runtime class dictionary)
- dossiers2.common.DossierBlocks.SerializableBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.SerializableBlockDescr.getChanges (Runtime class dictionary)
- dossiers2.common.DossierBlocks.array - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dossiers2.common.DossierBlocks.array - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.array.fromlist (Runtime class dictionary)
- dossiers2.common.DossierBlocks.array - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.array.tounicode (Runtime class dictionary)
- dossiers2.common.DossierBlocks.array - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.array.reverse (Runtime class dictionary)
- dossiers2.common.DossierBlocks.array - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.array.index (Runtime class dictionary)
- dossiers2.common.DossierBlocks.array - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.array.read (Runtime class dictionary)
- dossiers2.common.DossierBlocks.array - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.array.pop (Runtime class dictionary)
- dossiers2.common.DossierBlocks.array - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.array.tofile (Runtime class dictionary)
- dossiers2.common.DossierBlocks.array - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.array.tostring (Runtime class dictionary)
- dossiers2.common.DossierBlocks.array - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.array.remove (Runtime class dictionary)
- dossiers2.common.DossierBlocks.array - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.array.extend (Runtime class dictionary)
- dossiers2.common.DossierBlocks.array - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.array.fromunicode (Runtime class dictionary)
- dossiers2.common.DossierBlocks.array - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.array.append (Runtime class dictionary)
- dossiers2.common.DossierBlocks.array - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.array.count (Runtime class dictionary)
- dossiers2.common.DossierBlocks.array - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.array.buffer_info (Runtime class dictionary)
- dossiers2.common.DossierBlocks.array - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.array.fromstring (Runtime class dictionary)
- dossiers2.common.DossierBlocks.array - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.array.insert (Runtime class dictionary)
- dossiers2.common.DossierBlocks.array - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.array.write (Runtime class dictionary)
- dossiers2.common.DossierBlocks.array - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.array.tolist (Runtime class dictionary)
- dossiers2.common.DossierBlocks.array - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.array.byteswap (Runtime class dictionary)
- dossiers2.common.DossierBlocks.array - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.array.fromfile (Runtime class dictionary)
- dossiers2.common.DossierBlocks.Type - **INHERITS** -> typing.Generic (Runtime class __bases__)
- dossiers2.common.DossierBlocks.Type - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.Type._gorg (Runtime class dictionary)
- dossiers2.common.DossierBlocks.SerializableComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dossiers2.common.DossierBlocks.SerializableComponent - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.SerializableComponent.weak_eq (Runtime class dictionary)
- dossiers2.common.DossierBlocks.SerializableComponent - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.SerializableComponent.to_dict (Runtime class dictionary)
- dossiers2.common.DossierBlocks.SerializableComponent - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.SerializableComponent._SerializableComponent__writeStr (Runtime class dictionary)
- dossiers2.common.DossierBlocks.SerializableComponent - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.SerializableComponent.isFilled (Runtime class dictionary)
- dossiers2.common.DossierBlocks.SerializableComponent - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.SerializableComponent.copy (Runtime class dictionary)
- dossiers2.common.DossierBlocks.SerializableComponent - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.SerializableComponent._SerializableComponent__eq (Runtime class dictionary)
- dossiers2.common.DossierBlocks - **IMPORTS** -> weakref (Runtime module namespace reference)
- dossiers2.common.DossierBlocks.DossierBlockDescrInterface - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dossiers2.common.DossierBlocks.DossierBlockDescrInterface - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.DossierBlockDescrInterface.updateDossierCompDescr (Runtime class dictionary)
- dossiers2.common.DossierBlocks.DossierBlockDescrInterface - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.DossierBlockDescrInterface.getChanges (Runtime class dictionary)
- dossiers2.common.DossierBlocks.DossierBlockDescrInterface - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.DossierBlockDescrInterface.clear (Runtime class dictionary)
- dossiers2.common.DossierBlocks.DossierBlockDescrInterface - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.DossierBlockDescrInterface.expand (Runtime class dictionary)
- dossiers2.common.DossierBlocks - **IMPORTS** -> struct (Runtime module namespace reference)
- dossiers2.common.DossierBlocks.zip - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dossiers2.common.DossierBlocks.zip - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.zip.next (Runtime class dictionary)
- dossiers2.common.DossierBlocks.Tuple - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- dossiers2.common.DossierBlocks.Tuple - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.Tuple._gorg (Runtime class dictionary)
- dossiers2.common.DossierBlocks.ComponentBinSerializer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dossiers2.common.DossierBlocks.ComponentBinSerializer - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.ComponentBinSerializer.serialize (Runtime class dictionary)
- dossiers2.common.DossierBlocks.ComponentBinSerializer - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.ComponentBinSerializer._ComponentBinSerializer__serializeString (Runtime class dictionary)
- dossiers2.common.DossierBlocks.ComponentBinSerializer - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.ComponentBinSerializer._ComponentBinSerializer__serializeCustomType (Runtime class dictionary)
- dossiers2.common.DossierBlocks.ComponentBinSerializer - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.ComponentBinSerializer._ComponentBinSerializer__serializeArray (Runtime class dictionary)
- dossiers2.common.DossierBlocks.ComponentBinSerializer - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.ComponentBinSerializer._ComponentBinSerializer__serialize (Runtime class dictionary)
- dossiers2.common.DossierBlocks.Callable - **INHERITS** -> _abcoll.Callable (Runtime class __bases__)
- dossiers2.common.DossierBlocks.Callable - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dossiers2.common.DossierBlocks.Callable - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.Callable._gorg (Runtime class dictionary)
- dossiers2.common.DossierBlocks.range - **INHERITS** -> _abcoll.Sequence (Runtime class __bases__)
- dossiers2.common.DossierBlocks.range - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.range.count (Runtime class dictionary)
- dossiers2.common.DossierBlocks.range - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.range.index (Runtime class dictionary)
- dossiers2.common.DossierBlocks.range - **DECLARES_PROPERTY** -> dossiers2.common.DossierBlocks.range.stop (Runtime property descriptor)
- dossiers2.common.DossierBlocks.range - **DECLARES_PROPERTY** -> dossiers2.common.DossierBlocks.range.start (Runtime property descriptor)
- dossiers2.common.DossierBlocks.range - **DECLARES_PROPERTY** -> dossiers2.common.DossierBlocks.range.step (Runtime property descriptor)
- dossiers2.common.DossierBlocks.range - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.range._newrange__getitem_slice (Runtime class dictionary)
- dossiers2.common.DossierBlocks.StaticDossierBlockDescr - **INHERITS** -> dossiers2.common.DossierBlocks.DossierBlockDescrInterface (Runtime class __bases__)
- dossiers2.common.DossierBlocks.StaticDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.StaticDossierBlockDescr.clear (Runtime class dictionary)
- dossiers2.common.DossierBlocks.StaticDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.StaticDossierBlockDescr.get (Runtime class dictionary)
- dossiers2.common.DossierBlocks.StaticDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.StaticDossierBlockDescr._StaticDossierBlockDescr__getValuesForPacking (Runtime class dictionary)
- dossiers2.common.DossierBlocks.StaticDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.StaticDossierBlockDescr.updateDossierCompDescr (Runtime class dictionary)
- dossiers2.common.DossierBlocks.StaticDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.StaticDossierBlockDescr.expand (Runtime class dictionary)
- dossiers2.common.DossierBlocks.StaticDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.StaticDossierBlockDescr.getChanges (Runtime class dictionary)
- dossiers2.common.DossierBlocks.Iterable - **INHERITS** -> _abcoll.Iterable (Runtime class __bases__)
- dossiers2.common.DossierBlocks.Iterable - **INHERITS** -> typing.Generic (Runtime class __bases__)
- dossiers2.common.DossierBlocks.Iterable - **DECLARES_METHOD** -> dossiers2.common.DossierBlocks.Iterable._gorg (Runtime class dictionary)