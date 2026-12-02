# dossiers2.custom.battle_statistics_layouts

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Statistics and Analytics
- **Identifier:** REPL://module/dossiers2.custom.battle_statistics_layouts
- **Objects:** 132
- **Updated:** 2026-12-02 10:58:53

## Objects

### dossiers2.custom.battle_statistics_layouts

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/dossiers2/custom/battle_statistics_layouts.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 80, 
  "attribute_names": [
    "A15X15_2_BLOCK_LAYOUT", 
    "A15X15_BLOCK_LAYOUT", 
    "A15X15_STATS_DEPENDENCIES", 
    "A30X30_BLOCK_LAYOUT", 
    "A7X7_BLOCK_LAYOUT", 
    "A7X7_STATS_DEPENDENCIES", 
    "Any", 
    "BIT_STORAGES", 
    "BinarySetDossierBlockBuilder", 
    "BinarySetDossierBlockDescr", 
    "CLAN2_BLOCK_LAYOUT", 
    "CLAN_BLOCK_LAYOUT", 
    "CLAN_STATS_DEPENDENCIES", 
    "COMP7_BLOCK_LAYOUT", 
    "COMPANY2_BLOCK_LAYOUT", 
    "COMPANY_BLOCK_LAYOUT", 
    "Callable", 
    "ComponentBinSerializer", 
    "Dict", 
    "DictBlockBuilder", 
    "DictDossierBlockDescr", 
    "DossierBlockDescrInterface", 
    "EPIC_BATTLE_BLOCK_LAYOUT", 
    "EPIC_BATTLE_VEHICLE_BLOCK_LAYOUT", 
    "FALLOUT_BLOCK_LAYOUT", 
    "FALLOUT_VEHICLE_BLOCK_LAYOUT", 
    "FALLOUT_VEHICLE_BLOCK_LAYOUT_BASE", 
    "FORT_BATTLES_STATS_DEPENDENCIES", 
    "FORT_BLOCK_LAYOUT", 
    "FORT_BLOCK_LAYOUT_BASE", 
    "FORT_SORTIES_STATS_DEPENDENCIES", 
    "GLOBAL_MAP_BLOCK_LAYOUT", 
    "HISTORICAL_BLOCK_LAYOUT", 
    "HISTORICAL_STATS_DEPENDENCIES", 
    "IBlockBuilderWithRecordsLayout", 
    "Iterable", 
    "LOG_ERROR", 
    "List", 
    "ListBlockBuilder", 
    "ListDossierBlockDescr", 
    "MAX_15x15_AND_BEST_VEHICLE_BLOCK_LAYOUT", 
    "MAX_15x15_BLOCK_LAYOUT", 
    "MAX_AND_BEST_VEHICLE_BLOCK_LAYOUT", 
    "MAX_BLOCK_LAYOUT", 
    "MAX_COMP7_BLOCK_LAYOUT", 
    "MAX_FALLOUT_BLOCK_LAYOUT", 
    "MAX_FALLOUT_BLOCK_LAYOUT_WITH_AVATAR", 
    "RANKED_BLOCK_LAYOUT", 
    "RATED_7X7_BLOCK_LAYOUT", 
    "RECORDS", 
    "RECORD_INDICES", 
    "SerializableBlockBuilder", 
    "SerializableBlockDescr", 
    "SerializableComponent", 
    "SerializableComponentChildType", 
    "StaticDossierBlockDescr", 
    "StaticSizeBlockBuilder", 
    "TOTAL_STATS_DEPENDENCIES", 
    "TYPE_BLOCK_BUILDER", 
    "TYPE_CHECKING", 
    "Tuple", 
    "Type", 
    "Union", 
    "VEH_TYPE_FRAGS_DEPENDENCIES", 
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

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.Any

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockBuilder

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockBuilder._BinarySetDossierBlockBuilder__buildValueToPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, valueNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockBuilder"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockBuilder.build

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockBuilder"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr._BinarySetDossierBlockDescr__cleanEmptyBytes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr._BinarySetDossierBlockDescr__findSizeDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr._BinarySetDossierBlockDescr__toSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr._BinarySetDossierBlockDescr__unpack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, packedStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr.add

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr.expand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr.getChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr.updateDossierCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossierCompDescrArray, offset, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.Callable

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

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Python API and Object Model

### dossiers2.custom.battle_statistics_layouts.Callable._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.Callable"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Python API and Object Model

### dossiers2.custom.battle_statistics_layouts.ComponentBinSerializer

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### dossiers2.custom.battle_statistics_layouts.ComponentBinSerializer._ComponentBinSerializer__serialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, itemType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.ComponentBinSerializer"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### dossiers2.custom.battle_statistics_layouts.ComponentBinSerializer._ComponentBinSerializer__serializeArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, itemType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.ComponentBinSerializer"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### dossiers2.custom.battle_statistics_layouts.ComponentBinSerializer._ComponentBinSerializer__serializeCustomType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, obj)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.ComponentBinSerializer"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### dossiers2.custom.battle_statistics_layouts.ComponentBinSerializer._ComponentBinSerializer__serializeString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.ComponentBinSerializer"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### dossiers2.custom.battle_statistics_layouts.ComponentBinSerializer.serialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, target)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.ComponentBinSerializer"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### dossiers2.custom.battle_statistics_layouts.Dict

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.Dict._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.Dict"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.DictBlockBuilder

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.DictBlockBuilder.build

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.DictBlockBuilder"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr._DictDossierBlockDescr__unpack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr.expand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr.getChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr.iteritems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr.iterkeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr.itervalues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr.keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr.pop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr.setdefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, default)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr.updateDossierCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossierCompDescrArray, offset, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr.values

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.DossierBlockDescrInterface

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.DossierBlockDescrInterface.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.DossierBlockDescrInterface"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.DossierBlockDescrInterface.expand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.DossierBlockDescrInterface"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.DossierBlockDescrInterface.getChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.DossierBlockDescrInterface"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.DossierBlockDescrInterface.updateDossierCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossierCompDescrArray, offset, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.DossierBlockDescrInterface"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.IBlockBuilderWithRecordsLayout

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.IBlockBuilderWithRecordsLayout.build

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.IBlockBuilderWithRecordsLayout"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.Iterable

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.Iterable._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.Iterable"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.List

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.List._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.List"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.ListBlockBuilder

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.ListBlockBuilder.build

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.ListBlockBuilder"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.ListDossierBlockDescr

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.ListDossierBlockDescr._ListDossierBlockDescr__unpack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.ListDossierBlockDescr"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.ListDossierBlockDescr.append

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.ListDossierBlockDescr"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.ListDossierBlockDescr.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.ListDossierBlockDescr"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.ListDossierBlockDescr.count

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.ListDossierBlockDescr"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.ListDossierBlockDescr.expand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.ListDossierBlockDescr"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.ListDossierBlockDescr.extend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.ListDossierBlockDescr"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.ListDossierBlockDescr.getChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.ListDossierBlockDescr"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.ListDossierBlockDescr.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.ListDossierBlockDescr"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.ListDossierBlockDescr.updateDossierCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossierCompDescrArray, offset, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.ListDossierBlockDescr"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.SerializableBlockBuilder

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.SerializableBlockBuilder.build

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.SerializableBlockBuilder"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.SerializableBlockDescr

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.SerializableBlockDescr.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.SerializableBlockDescr"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.SerializableBlockDescr.expand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.SerializableBlockDescr"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.SerializableBlockDescr.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.SerializableBlockDescr"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.SerializableBlockDescr.getChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.SerializableBlockDescr"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.SerializableBlockDescr.updateDossierCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossierCompDescrArray, offset, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.SerializableBlockDescr"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.SerializableComponent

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### dossiers2.custom.battle_statistics_layouts.SerializableComponent._SerializableComponent__eq

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other, ignoreFlags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.SerializableComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### dossiers2.custom.battle_statistics_layouts.SerializableComponent._SerializableComponent__writeStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stream)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.SerializableComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### dossiers2.custom.battle_statistics_layouts.SerializableComponent.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.SerializableComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### dossiers2.custom.battle_statistics_layouts.SerializableComponent.isFilled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.SerializableComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### dossiers2.custom.battle_statistics_layouts.SerializableComponent.to_dict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.SerializableComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### dossiers2.custom.battle_statistics_layouts.SerializableComponent.weak_eq

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.SerializableComponent"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### dossiers2.custom.battle_statistics_layouts.SerializableComponentChildType

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### dossiers2.custom.battle_statistics_layouts.StaticDossierBlockDescr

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.StaticDossierBlockDescr._StaticDossierBlockDescr__getValuesForPacking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.StaticDossierBlockDescr"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.StaticDossierBlockDescr.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.StaticDossierBlockDescr"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.StaticDossierBlockDescr.expand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.StaticDossierBlockDescr"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.StaticDossierBlockDescr.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.StaticDossierBlockDescr"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.StaticDossierBlockDescr.getChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.StaticDossierBlockDescr"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.StaticDossierBlockDescr.updateDossierCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossierCompDescrArray, offset, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.StaticDossierBlockDescr"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.StaticSizeBlockBuilder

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.StaticSizeBlockBuilder.build

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.StaticSizeBlockBuilder"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.TYPE_BLOCK_BUILDER

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.Tuple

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.Tuple._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.Tuple"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.Type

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.Type._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.Type"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.Union

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.array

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Store and Purchases, XML and Game Configuration

### dossiers2.custom.battle_statistics_layouts.array.append

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

append(x)

Append new value x to the end of the array.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.array"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.array.buffer_info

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
  "owner_class": "dossiers2.custom.battle_statistics_layouts.array"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, XML and Game Configuration

### dossiers2.custom.battle_statistics_layouts.array.byteswap

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

byteswap()

Byteswap all items of the array.  If the items in the array are not 1, 2,
4, or 8 bytes in size, RuntimeError is raised.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.array"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.array.count

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

count(x)

Return number of occurrences of x in the array.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.array"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.array.extend

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

extend(array or iterable)

 Append items to the end of the array.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.array"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.array.fromfile

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

fromfile(f, n)

Read n objects from the file object f and append them to the end of the
array.  Also called as read.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.array"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.array.fromlist

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

fromlist(list)

Append items to array from list.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.array"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.array.fromstring

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

fromstring(string)

Appends items from the string, interpreting it as an array of machine
values,as if it had been read from a file using the fromfile() method).

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.array"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.array.fromunicode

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
  "owner_class": "dossiers2.custom.battle_statistics_layouts.array"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### dossiers2.custom.battle_statistics_layouts.array.index

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

index(x)

Return index of first occurrence of x in the array.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.array"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.array.insert

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

insert(i,x)

Insert a new item x into the array before position i.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.array"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.array.pop

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

pop([i])

Return the i-th element and delete it from the array. i defaults to -1.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.array"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.array.read

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

fromfile(f, n)

Read n objects from the file object f and append them to the end of the
array.  Also called as read.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.array"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.array.remove

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

remove(x)

Remove the first occurrence of x in the array.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.array"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.array.reverse

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

reverse()

Reverse the order of the items in the array.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.array"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.array.tofile

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tofile(f)

Write all items (as machine values) to the file object f.  Also called as
write.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.array"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.array.tolist

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tolist() -> list

Convert array to an ordinary list with the same items.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.array"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.array.tostring

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tostring() -> string

Convert the array to an array of machine values and return the string
representation.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.array"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.array.tounicode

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
  "owner_class": "dossiers2.custom.battle_statistics_layouts.array"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### dossiers2.custom.battle_statistics_layouts.array.write

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tofile(f)

Write all items (as machine values) to the file object f.  Also called as
write.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.array"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.range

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.range._newrange__getitem_slice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slce)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.range"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.range.count

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.range"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.range.index

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.range"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.range.start

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dossiers2.custom.battle_statistics_layouts.range"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.range.step

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dossiers2.custom.battle_statistics_layouts.range"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.range.stop

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dossiers2.custom.battle_statistics_layouts.range"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### dossiers2.custom.battle_statistics_layouts.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### dossiers2.custom.battle_statistics_layouts.xrange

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.zip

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### dossiers2.custom.battle_statistics_layouts.zip.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.battle_statistics_layouts.zip"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

## Relationships

- dossiers2.custom.battle_statistics_layouts.ListDossierBlockDescr - **INHERITS** -> dossiers2.common.DossierBlocks.DossierBlockDescrInterface (Runtime class __bases__)
- dossiers2.custom.battle_statistics_layouts.ListDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.ListDossierBlockDescr.append (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.ListDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.ListDossierBlockDescr.count (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.ListDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.ListDossierBlockDescr.extend (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.ListDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.ListDossierBlockDescr._ListDossierBlockDescr__unpack (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.ListDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.ListDossierBlockDescr.remove (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.ListDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.ListDossierBlockDescr.updateDossierCompDescr (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.ListDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.ListDossierBlockDescr.expand (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.ListDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.ListDossierBlockDescr.clear (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.ListDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.ListDossierBlockDescr.getChanges (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.xrange - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dossiers2.custom.battle_statistics_layouts.DictBlockBuilder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dossiers2.custom.battle_statistics_layouts.DictBlockBuilder - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.DictBlockBuilder.build (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.Dict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- dossiers2.custom.battle_statistics_layouts.Dict - **INHERITS** -> typing.MutableMapping (Runtime class __bases__)
- dossiers2.custom.battle_statistics_layouts.Dict - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.Dict._gorg (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.SerializableBlockDescr - **INHERITS** -> dossiers2.common.DossierBlocks.DossierBlockDescrInterface (Runtime class __bases__)
- dossiers2.custom.battle_statistics_layouts.SerializableBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.SerializableBlockDescr.clear (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.SerializableBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.SerializableBlockDescr.get (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.SerializableBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.SerializableBlockDescr.updateDossierCompDescr (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.SerializableBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.SerializableBlockDescr.expand (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.SerializableBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.SerializableBlockDescr.getChanges (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.array - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dossiers2.custom.battle_statistics_layouts.array - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.array.fromlist (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.array - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.array.tounicode (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.array - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.array.reverse (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.array - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.array.index (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.array - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.array.read (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.array - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.array.pop (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.array - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.array.tofile (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.array - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.array.tostring (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.array - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.array.remove (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.array - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.array.extend (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.array - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.array.fromunicode (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.array - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.array.append (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.array - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.array.count (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.array - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.array.buffer_info (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.array - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.array.fromstring (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.array - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.array.insert (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.array - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.array.write (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.array - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.array.tolist (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.array - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.array.byteswap (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.array - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.array.fromfile (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.Type - **INHERITS** -> typing.Generic (Runtime class __bases__)
- dossiers2.custom.battle_statistics_layouts.Type - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.Type._gorg (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.SerializableComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dossiers2.custom.battle_statistics_layouts.SerializableComponent - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.SerializableComponent.weak_eq (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.SerializableComponent - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.SerializableComponent.to_dict (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.SerializableComponent - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.SerializableComponent._SerializableComponent__writeStr (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.SerializableComponent - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.SerializableComponent.isFilled (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.SerializableComponent - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.SerializableComponent.copy (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.SerializableComponent - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.SerializableComponent._SerializableComponent__eq (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.DossierBlockDescrInterface - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dossiers2.custom.battle_statistics_layouts.DossierBlockDescrInterface - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.DossierBlockDescrInterface.updateDossierCompDescr (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.DossierBlockDescrInterface - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.DossierBlockDescrInterface.getChanges (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.DossierBlockDescrInterface - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.DossierBlockDescrInterface.clear (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.DossierBlockDescrInterface - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.DossierBlockDescrInterface.expand (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts - **IMPORTS** -> struct (Runtime module namespace reference)
- dossiers2.custom.battle_statistics_layouts.zip - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dossiers2.custom.battle_statistics_layouts.zip - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.zip.next (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.Callable - **INHERITS** -> _abcoll.Callable (Runtime class __bases__)
- dossiers2.custom.battle_statistics_layouts.Callable - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dossiers2.custom.battle_statistics_layouts.Callable - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.Callable._gorg (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.SerializableBlockBuilder - **INHERITS** -> dossiers2.common.DossierBlockBuilders.IBlockBuilderWithRecordsLayout (Runtime class __bases__)
- dossiers2.custom.battle_statistics_layouts.SerializableBlockBuilder - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.SerializableBlockBuilder.build (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts - **IMPORTS** -> typing (Runtime module namespace reference)
- dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockBuilder - **INHERITS** -> dossiers2.common.DossierBlockBuilders.IBlockBuilderWithRecordsLayout (Runtime class __bases__)
- dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockBuilder - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockBuilder.build (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockBuilder - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockBuilder._BinarySetDossierBlockBuilder__buildValueToPosition (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.ListBlockBuilder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dossiers2.custom.battle_statistics_layouts.ListBlockBuilder - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.ListBlockBuilder.build (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr - **INHERITS** -> dossiers2.common.DossierBlocks.DossierBlockDescrInterface (Runtime class __bases__)
- dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr.get (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr.keys (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr.pop (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr.iteritems (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr.iterkeys (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr.setdefault (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr.items (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr.clear (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr._DictDossierBlockDescr__unpack (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr.values (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr.expand (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr.itervalues (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr.updateDossierCompDescr (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.DictDossierBlockDescr.getChanges (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.List - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- dossiers2.custom.battle_statistics_layouts.List - **INHERITS** -> typing.MutableSequence (Runtime class __bases__)
- dossiers2.custom.battle_statistics_layouts.List - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.List._gorg (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.IBlockBuilderWithRecordsLayout - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dossiers2.custom.battle_statistics_layouts.IBlockBuilderWithRecordsLayout - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.IBlockBuilderWithRecordsLayout.build (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr - **INHERITS** -> dossiers2.common.DossierBlocks.DossierBlockDescrInterface (Runtime class __bases__)
- dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr.expand (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr._BinarySetDossierBlockDescr__unpack (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr._BinarySetDossierBlockDescr__cleanEmptyBytes (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr._BinarySetDossierBlockDescr__toSet (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr._BinarySetDossierBlockDescr__findSizeDiff (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr.clear (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr.remove (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr.add (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr.updateDossierCompDescr (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.BinarySetDossierBlockDescr.getChanges (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.ComponentBinSerializer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dossiers2.custom.battle_statistics_layouts.ComponentBinSerializer - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.ComponentBinSerializer.serialize (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.ComponentBinSerializer - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.ComponentBinSerializer._ComponentBinSerializer__serializeString (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.ComponentBinSerializer - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.ComponentBinSerializer._ComponentBinSerializer__serializeCustomType (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.ComponentBinSerializer - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.ComponentBinSerializer._ComponentBinSerializer__serializeArray (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.ComponentBinSerializer - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.ComponentBinSerializer._ComponentBinSerializer__serialize (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.Tuple - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- dossiers2.custom.battle_statistics_layouts.Tuple - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.Tuple._gorg (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts - **IMPORTS** -> weakref (Runtime module namespace reference)
- dossiers2.custom.battle_statistics_layouts.range - **INHERITS** -> _abcoll.Sequence (Runtime class __bases__)
- dossiers2.custom.battle_statistics_layouts.range - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.range.count (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.range - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.range.index (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.range - **DECLARES_PROPERTY** -> dossiers2.custom.battle_statistics_layouts.range.stop (Runtime property descriptor)
- dossiers2.custom.battle_statistics_layouts.range - **DECLARES_PROPERTY** -> dossiers2.custom.battle_statistics_layouts.range.start (Runtime property descriptor)
- dossiers2.custom.battle_statistics_layouts.range - **DECLARES_PROPERTY** -> dossiers2.custom.battle_statistics_layouts.range.step (Runtime property descriptor)
- dossiers2.custom.battle_statistics_layouts.range - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.range._newrange__getitem_slice (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.StaticSizeBlockBuilder - **INHERITS** -> dossiers2.common.DossierBlockBuilders.IBlockBuilderWithRecordsLayout (Runtime class __bases__)
- dossiers2.custom.battle_statistics_layouts.StaticSizeBlockBuilder - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.StaticSizeBlockBuilder.build (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.StaticDossierBlockDescr - **INHERITS** -> dossiers2.common.DossierBlocks.DossierBlockDescrInterface (Runtime class __bases__)
- dossiers2.custom.battle_statistics_layouts.StaticDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.StaticDossierBlockDescr.clear (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.StaticDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.StaticDossierBlockDescr.get (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.StaticDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.StaticDossierBlockDescr._StaticDossierBlockDescr__getValuesForPacking (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.StaticDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.StaticDossierBlockDescr.updateDossierCompDescr (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.StaticDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.StaticDossierBlockDescr.expand (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.StaticDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.StaticDossierBlockDescr.getChanges (Runtime class dictionary)
- dossiers2.custom.battle_statistics_layouts.Iterable - **INHERITS** -> _abcoll.Iterable (Runtime class __bases__)
- dossiers2.custom.battle_statistics_layouts.Iterable - **INHERITS** -> typing.Generic (Runtime class __bases__)
- dossiers2.custom.battle_statistics_layouts.Iterable - **DECLARES_METHOD** -> dossiers2.custom.battle_statistics_layouts.Iterable._gorg (Runtime class dictionary)