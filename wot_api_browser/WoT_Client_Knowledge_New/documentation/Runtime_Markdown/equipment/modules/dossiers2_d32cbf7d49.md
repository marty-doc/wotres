# dossiers2

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/dossiers2
- **Objects:** 199
- **Updated:** 2026-12-02 10:58:52

## Objects

### dossiers2

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/dossiers2/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 122, 
  "attribute_names": [
    "ACCOUNT_DOSSIER_UPDATE_FUNCTION_TEMPLATE", 
    "ACCOUNT_DOSSIER_VERSION", 
    "AccountDossierVersionUpdater", 
    "Any", 
    "BIT_STORAGES", 
    "BLOCK_SIZE_RECORD_FORMAT", 
    "BinarySetDossierBlockBuilder", 
    "BinarySetDossierBlockDescr", 
    "CLAN_DOSSIER_UPDATE_FUNCTION_TEMPLATE", 
    "CLAN_DOSSIER_VERSION", 
    "CLUB_DOSSIER_UPDATE_FUNCTION_TEMPLATE", 
    "CLUB_DOSSIER_VERSION", 
    "Callable", 
    "ClanDossierVersionUpdater", 
    "ClubDossierVersionUpdater", 
    "ComponentBinSerializer", 
    "DOSSIER_TYPE", 
    "Dict", 
    "DictBlockBuilder", 
    "DictDossierBlockDescr", 
    "DossierBlockDescrInterface", 
    "DossierBuilder", 
    "DossierVersionUpdaterBase", 
    "IBlockBuilderWithRecordsLayout", 
    "Iterable", 
    "LOG_DEBUG_DEV", 
    "LOG_ERROR", 
    "List", 
    "ListBlockBuilder", 
    "ListDossierBlockDescr", 
    "RATED7X7_DOSSIER_UPDATE_FUNCTION_TEMPLATE", 
    "RATED7X7_DOSSIER_VERSION", 
    "RECORDS", 
    "RECORD_CONFIGS", 
    "RECORD_INDICES", 
    "Rated7x7DossierVersionUpdater", 
    "SerializableBlockBuilder", 
    "SerializableBlockDescr", 
    "SerializableComponent", 
    "SerializableComponentChildType", 
    "StaticDossierBlockDescr", 
    "StaticSizeBlockBuilder", 
    "TANKMAN_DOSSIER_UPDATE_FUNCTION_TEMPLATE", 
    "TANKMAN_DOSSIER_VERSION", 
    "TYPE_BLOCK_BUILDER", 
    "TYPE_CHECKING", 
    "TankmanDossierVersionUpdater", 
    "Tuple", 
    "Type", 
    "Union", 
    "VEHICLE_DOSSIER_MINIMAL_SUPPORTED_VERSION", 
    "VEHICLE_DOSSIER_UPDATE_FUNCTION_TEMPLATE", 
    "VEHICLE_DOSSIER_VERSION", 
    "VERSION_RECORD_FORMAT", 
    "VehicleDossierVersionUpdater", 
    "VersionUpdaterBase", 
    "absolute_import", 
    "accountDossierLayout", 
    "addBlock", 
    "addRecords", 
    "addSeasonRecord", 
    "archiveCutSeasons", 
    "archiveMaxSeasons", 
    "archiveSeasons", 
    "array", 
    "clanDossierLayout", 
    "clubDossierLayout", 
    "common", 
    "custom", 
    "division", 
    "dossiers2", 
    "getAccountDossierDescr", 
    "getAccountDossierVersion", 
    "getBinarySetValue", 
    "getBlockCompDescr", 
    "getBlockSize", 
    "getClanDossierDescr", 
    "getClubDossierDescr", 
    "getDictBlockRecordValues", 
    "getDossierVersion", 
    "getHeader", 
    "getNewBinarySetBlockValues", 
    "getNewStaticSizeBlockValues", 
    "getRated7x7DossierDescr", 
    "getStaticSizeBlockRecordValues", 
    "getTankmanDossierDescr", 
    "getTankmanDossierVersion", 
    "getVehicleDossierDescr", 
    "getVehicleDossierVersion", 
    "init", 
    "partial", 
    "range", 
    "rated7x7DossierLayout", 
    "removeBlock", 
    "removeRecords", 
    "setBlockCompDescr", 
    "setStaticSizeBlockRecordValues", 
    "setVersion", 
    "singleton", 
    "struct", 
    "sys", 
    "time", 
    "tmanDossierLayout", 
    "typing", 
    "ui", 
    "updateBinaryBlockRecords", 
    "updateDictRecords", 
    "updateStaticSizeBlockRecords", 
    "updaters", 
    "vehicleDossierLayout", 
    "viewitems", 
    "viewvalues", 
    "weakref", 
    "xrange", 
    "zip"
  ]
}

### dossiers2.ACCOUNT_DOSSIER_UPDATE_FUNCTION_TEMPLATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

__updateFromAccountDossier%d

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### dossiers2.ACCOUNT_DOSSIER_VERSION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

172

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### dossiers2.AccountDossierVersionUpdater

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_updaters", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_template", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_module", 
      "type": "__builtin__.module"
    }, 
    {
      "name": "_latestVersion", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_DossierVersionUpdaterBase__logID", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_startVersion", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "dossiers2.custom.updaters.AccountDossierVersionUpdater"
}

### dossiers2.Any

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.BLOCK_SIZE_RECORD_FORMAT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

H

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### dossiers2.BinarySetDossierBlockBuilder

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

### dossiers2.BinarySetDossierBlockBuilder._BinarySetDossierBlockBuilder__buildValueToPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, valueNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.BinarySetDossierBlockBuilder"
}

### dossiers2.BinarySetDossierBlockBuilder.build

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.BinarySetDossierBlockBuilder"
}

### dossiers2.BinarySetDossierBlockDescr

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

### dossiers2.BinarySetDossierBlockDescr._BinarySetDossierBlockDescr__cleanEmptyBytes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.BinarySetDossierBlockDescr"
}

### dossiers2.BinarySetDossierBlockDescr._BinarySetDossierBlockDescr__findSizeDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.BinarySetDossierBlockDescr"
}

### dossiers2.BinarySetDossierBlockDescr._BinarySetDossierBlockDescr__toSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.BinarySetDossierBlockDescr"
}

### dossiers2.BinarySetDossierBlockDescr._BinarySetDossierBlockDescr__unpack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, packedStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.BinarySetDossierBlockDescr"
}

### dossiers2.BinarySetDossierBlockDescr.add

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.BinarySetDossierBlockDescr"
}

### dossiers2.BinarySetDossierBlockDescr.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.BinarySetDossierBlockDescr"
}

### dossiers2.BinarySetDossierBlockDescr.expand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.BinarySetDossierBlockDescr"
}

### dossiers2.BinarySetDossierBlockDescr.getChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.BinarySetDossierBlockDescr"
}

### dossiers2.BinarySetDossierBlockDescr.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.BinarySetDossierBlockDescr"
}

### dossiers2.BinarySetDossierBlockDescr.updateDossierCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossierCompDescrArray, offset, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.BinarySetDossierBlockDescr"
}

### dossiers2.CLAN_DOSSIER_UPDATE_FUNCTION_TEMPLATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

__updateFromClanDossier%d

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Clans and Team Play

### dossiers2.CLAN_DOSSIER_VERSION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Clans and Team Play

### dossiers2.CLUB_DOSSIER_UPDATE_FUNCTION_TEMPLATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

__updateFromClubDossier%d

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### dossiers2.CLUB_DOSSIER_VERSION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### dossiers2.Callable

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

### dossiers2.Callable._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.Callable"
}

**Additional Topics:** Client-Server Communication, Python API and Object Model

### dossiers2.ClanDossierVersionUpdater

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_updaters", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_template", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_module", 
      "type": "__builtin__.module"
    }, 
    {
      "name": "_latestVersion", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_DossierVersionUpdaterBase__logID", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_startVersion", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "dossiers2.custom.updaters.ClanDossierVersionUpdater"
}

**Additional Topics:** Clans and Team Play

### dossiers2.ClubDossierVersionUpdater

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_updaters", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_template", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_module", 
      "type": "__builtin__.module"
    }, 
    {
      "name": "_latestVersion", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_DossierVersionUpdaterBase__logID", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_startVersion", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "dossiers2.custom.updaters.ClubDossierVersionUpdater"
}

### dossiers2.ComponentBinSerializer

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

### dossiers2.ComponentBinSerializer._ComponentBinSerializer__serialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, itemType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.ComponentBinSerializer"
}

**Additional Topics:** Entities and Components, User Interface

### dossiers2.ComponentBinSerializer._ComponentBinSerializer__serializeArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, itemType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.ComponentBinSerializer"
}

**Additional Topics:** Entities and Components, User Interface

### dossiers2.ComponentBinSerializer._ComponentBinSerializer__serializeCustomType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, obj)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.ComponentBinSerializer"
}

**Additional Topics:** Entities and Components, User Interface

### dossiers2.ComponentBinSerializer._ComponentBinSerializer__serializeString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.ComponentBinSerializer"
}

**Additional Topics:** Entities and Components, User Interface

### dossiers2.ComponentBinSerializer.serialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, target)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.ComponentBinSerializer"
}

**Additional Topics:** Entities and Components, User Interface

### dossiers2.DOSSIER_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ACCOUNT", 
    "CLAN", 
    "CLUB", 
    "FORTIFIED_REGIONS", 
    "RATED7X7", 
    "TANKMAN", 
    "VEHICLE"
  ], 
  "bases": []
}

### dossiers2.Dict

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

### dossiers2.Dict._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.Dict"
}

### dossiers2.DictBlockBuilder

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

### dossiers2.DictBlockBuilder.build

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.DictBlockBuilder"
}

### dossiers2.DictDossierBlockDescr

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

### dossiers2.DictDossierBlockDescr._DictDossierBlockDescr__unpack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.DictDossierBlockDescr"
}

### dossiers2.DictDossierBlockDescr.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.DictDossierBlockDescr"
}

### dossiers2.DictDossierBlockDescr.expand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.DictDossierBlockDescr"
}

### dossiers2.DictDossierBlockDescr.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.DictDossierBlockDescr"
}

### dossiers2.DictDossierBlockDescr.getChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.DictDossierBlockDescr"
}

### dossiers2.DictDossierBlockDescr.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.DictDossierBlockDescr"
}

### dossiers2.DictDossierBlockDescr.iteritems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.DictDossierBlockDescr"
}

### dossiers2.DictDossierBlockDescr.iterkeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.DictDossierBlockDescr"
}

### dossiers2.DictDossierBlockDescr.itervalues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.DictDossierBlockDescr"
}

### dossiers2.DictDossierBlockDescr.keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.DictDossierBlockDescr"
}

### dossiers2.DictDossierBlockDescr.pop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.DictDossierBlockDescr"
}

### dossiers2.DictDossierBlockDescr.setdefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, default)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.DictDossierBlockDescr"
}

### dossiers2.DictDossierBlockDescr.updateDossierCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossierCompDescrArray, offset, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.DictDossierBlockDescr"
}

### dossiers2.DictDossierBlockDescr.values

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.DictDossierBlockDescr"
}

### dossiers2.DossierBlockDescrInterface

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

### dossiers2.DossierBlockDescrInterface.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.DossierBlockDescrInterface"
}

### dossiers2.DossierBlockDescrInterface.expand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.DossierBlockDescrInterface"
}

### dossiers2.DossierBlockDescrInterface.getChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.DossierBlockDescrInterface"
}

### dossiers2.DossierBlockDescrInterface.updateDossierCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossierCompDescrArray, offset, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.DossierBlockDescrInterface"
}

### dossiers2.DossierBuilder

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

### dossiers2.DossierBuilder.build

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.DossierBuilder"
}

### dossiers2.DossierVersionUpdaterBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "updateVersion"
  ], 
  "bases": [
    "VersionUpdater.VersionUpdaterBase"
  ]
}

### dossiers2.DossierVersionUpdaterBase.updateVersion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentVersion, compDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.DossierVersionUpdaterBase"
}

### dossiers2.IBlockBuilderWithRecordsLayout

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

### dossiers2.IBlockBuilderWithRecordsLayout.build

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.IBlockBuilderWithRecordsLayout"
}

### dossiers2.Iterable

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

### dossiers2.Iterable._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.Iterable"
}

### dossiers2.LOG_DEBUG_DEV

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### dossiers2.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.List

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

### dossiers2.List._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.List"
}

### dossiers2.ListBlockBuilder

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

### dossiers2.ListBlockBuilder.build

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.ListBlockBuilder"
}

### dossiers2.ListDossierBlockDescr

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

### dossiers2.ListDossierBlockDescr._ListDossierBlockDescr__unpack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.ListDossierBlockDescr"
}

### dossiers2.ListDossierBlockDescr.append

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.ListDossierBlockDescr"
}

### dossiers2.ListDossierBlockDescr.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.ListDossierBlockDescr"
}

### dossiers2.ListDossierBlockDescr.count

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.ListDossierBlockDescr"
}

### dossiers2.ListDossierBlockDescr.expand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.ListDossierBlockDescr"
}

### dossiers2.ListDossierBlockDescr.extend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.ListDossierBlockDescr"
}

### dossiers2.ListDossierBlockDescr.getChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.ListDossierBlockDescr"
}

### dossiers2.ListDossierBlockDescr.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.ListDossierBlockDescr"
}

### dossiers2.ListDossierBlockDescr.updateDossierCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossierCompDescrArray, offset, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.ListDossierBlockDescr"
}

### dossiers2.RATED7X7_DOSSIER_UPDATE_FUNCTION_TEMPLATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

__updateFromRated7x7Dossier%d

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### dossiers2.RATED7X7_DOSSIER_VERSION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### dossiers2.Rated7x7DossierVersionUpdater

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_updaters", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_template", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_module", 
      "type": "__builtin__.module"
    }, 
    {
      "name": "_latestVersion", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_DossierVersionUpdaterBase__logID", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_startVersion", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "dossiers2.custom.updaters.Rated7x7DossierVersionUpdater"
}

### dossiers2.SerializableBlockBuilder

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

### dossiers2.SerializableBlockBuilder.build

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.SerializableBlockBuilder"
}

### dossiers2.SerializableBlockDescr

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

### dossiers2.SerializableBlockDescr.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.SerializableBlockDescr"
}

### dossiers2.SerializableBlockDescr.expand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.SerializableBlockDescr"
}

### dossiers2.SerializableBlockDescr.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.SerializableBlockDescr"
}

### dossiers2.SerializableBlockDescr.getChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.SerializableBlockDescr"
}

### dossiers2.SerializableBlockDescr.updateDossierCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossierCompDescrArray, offset, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.SerializableBlockDescr"
}

### dossiers2.SerializableComponent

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

### dossiers2.SerializableComponent._SerializableComponent__eq

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other, ignoreFlags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.SerializableComponent"
}

**Additional Topics:** Entities and Components, User Interface

### dossiers2.SerializableComponent._SerializableComponent__writeStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stream)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.SerializableComponent"
}

**Additional Topics:** Entities and Components, User Interface

### dossiers2.SerializableComponent.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.SerializableComponent"
}

**Additional Topics:** Entities and Components, User Interface

### dossiers2.SerializableComponent.isFilled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.SerializableComponent"
}

**Additional Topics:** Entities and Components, User Interface

### dossiers2.SerializableComponent.to_dict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.SerializableComponent"
}

**Additional Topics:** Entities and Components, User Interface

### dossiers2.SerializableComponent.weak_eq

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.SerializableComponent"
}

**Additional Topics:** Entities and Components, User Interface

### dossiers2.SerializableComponentChildType

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface

### dossiers2.StaticDossierBlockDescr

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

### dossiers2.StaticDossierBlockDescr._StaticDossierBlockDescr__getValuesForPacking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.StaticDossierBlockDescr"
}

### dossiers2.StaticDossierBlockDescr.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.StaticDossierBlockDescr"
}

### dossiers2.StaticDossierBlockDescr.expand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.StaticDossierBlockDescr"
}

### dossiers2.StaticDossierBlockDescr.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.StaticDossierBlockDescr"
}

### dossiers2.StaticDossierBlockDescr.getChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.StaticDossierBlockDescr"
}

### dossiers2.StaticDossierBlockDescr.updateDossierCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossierCompDescrArray, offset, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.StaticDossierBlockDescr"
}

### dossiers2.StaticSizeBlockBuilder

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

### dossiers2.StaticSizeBlockBuilder.build

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.StaticSizeBlockBuilder"
}

### dossiers2.TANKMAN_DOSSIER_UPDATE_FUNCTION_TEMPLATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

__updateFromTankmanDossier%d

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Vehicles

### dossiers2.TANKMAN_DOSSIER_VERSION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

66

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Vehicles

### dossiers2.TYPE_BLOCK_BUILDER

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### dossiers2.TankmanDossierVersionUpdater

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_updaters", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_template", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_module", 
      "type": "__builtin__.module"
    }, 
    {
      "name": "_latestVersion", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_DossierVersionUpdaterBase__logID", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_startVersion", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "dossiers2.custom.updaters.TankmanDossierVersionUpdater"
}

**Additional Topics:** Vehicles

### dossiers2.Tuple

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

### dossiers2.Tuple._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.Tuple"
}

### dossiers2.Type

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

### dossiers2.Type._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.Type"
}

### dossiers2.Union

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.VEHICLE_DOSSIER_MINIMAL_SUPPORTED_VERSION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

64

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Vehicles

### dossiers2.VEHICLE_DOSSIER_UPDATE_FUNCTION_TEMPLATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

__updateFromVehicleDossier%d

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Vehicles

### dossiers2.VEHICLE_DOSSIER_VERSION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

117

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Vehicles

### dossiers2.VERSION_RECORD_FORMAT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

H

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### dossiers2.VehicleDossierVersionUpdater

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_updaters", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_template", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_module", 
      "type": "__builtin__.module"
    }, 
    {
      "name": "_latestVersion", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_DossierVersionUpdaterBase__logID", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_startVersion", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "dossiers2.custom.updaters.VehicleDossierVersionUpdater"
}

**Additional Topics:** Vehicles

### dossiers2.VersionUpdaterBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_VersionUpdaterBase__buildUpdaters", 
    "_VersionUpdaterBase__getUpdaters", 
    "_updateToLatestVersion", 
    "latestVersion"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### dossiers2.VersionUpdaterBase._VersionUpdaterBase__buildUpdaters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.VersionUpdaterBase"
}

### dossiers2.VersionUpdaterBase._VersionUpdaterBase__getUpdaters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, startVersion)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.VersionUpdaterBase"
}

### dossiers2.VersionUpdaterBase._updateToLatestVersion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, versionOrGetter, checkerForCallback, logID, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.VersionUpdaterBase"
}

### dossiers2.VersionUpdaterBase.latestVersion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dossiers2.VersionUpdaterBase"
}

### dossiers2.addBlock

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.addRecords

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (updateCtx, block, recordFormats, defaults)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.addSeasonRecord

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (updateCtx, seasonKey, fields, values)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.archiveCutSeasons

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (archiveName, seasonsNumber, ctx)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** File System and Packages

### dossiers2.archiveMaxSeasons

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (archiveName, seasonsNumber, ctx, maxSeasonsPacking)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** File System and Packages

### dossiers2.archiveSeasons

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (archiveName, seasonsNumber, ctx, seasonsPacking, seasonsNewPacking)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** File System and Packages

### dossiers2.array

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

### dossiers2.array.append

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

append(x)

Append new value x to the end of the array.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.array"
}

### dossiers2.array.buffer_info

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
  "owner_class": "dossiers2.array"
}

**Additional Topics:** XML and Game Configuration

### dossiers2.array.byteswap

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

byteswap()

Byteswap all items of the array.  If the items in the array are not 1, 2,
4, or 8 bytes in size, RuntimeError is raised.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.array"
}

### dossiers2.array.count

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

count(x)

Return number of occurrences of x in the array.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.array"
}

### dossiers2.array.extend

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

extend(array or iterable)

 Append items to the end of the array.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.array"
}

### dossiers2.array.fromfile

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

fromfile(f, n)

Read n objects from the file object f and append them to the end of the
array.  Also called as read.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.array"
}

**Additional Topics:** Client-Server Communication

### dossiers2.array.fromlist

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

fromlist(list)

Append items to array from list.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.array"
}

### dossiers2.array.fromstring

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

fromstring(string)

Appends items from the string, interpreting it as an array of machine
values,as if it had been read from a file using the fromfile() method).

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.array"
}

### dossiers2.array.fromunicode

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
  "owner_class": "dossiers2.array"
}

**Additional Topics:** Localization and Text

### dossiers2.array.index

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

index(x)

Return index of first occurrence of x in the array.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.array"
}

### dossiers2.array.insert

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

insert(i,x)

Insert a new item x into the array before position i.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.array"
}

### dossiers2.array.pop

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

pop([i])

Return the i-th element and delete it from the array. i defaults to -1.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.array"
}

### dossiers2.array.read

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

fromfile(f, n)

Read n objects from the file object f and append them to the end of the
array.  Also called as read.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.array"
}

**Additional Topics:** Client-Server Communication

### dossiers2.array.remove

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

remove(x)

Remove the first occurrence of x in the array.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.array"
}

### dossiers2.array.reverse

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

reverse()

Reverse the order of the items in the array.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.array"
}

### dossiers2.array.tofile

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tofile(f)

Write all items (as machine values) to the file object f.  Also called as
write.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.array"
}

**Additional Topics:** Client-Server Communication

### dossiers2.array.tolist

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tolist() -> list

Convert array to an ordinary list with the same items.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.array"
}

### dossiers2.array.tostring

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tostring() -> string

Convert the array to an array of machine values and return the string
representation.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.array"
}

### dossiers2.array.tounicode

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
  "owner_class": "dossiers2.array"
}

**Additional Topics:** Localization and Text

### dossiers2.array.write

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tofile(f)

Write all items (as machine values) to the file object f.  Also called as
write.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.array"
}

**Additional Topics:** Client-Server Communication

### dossiers2.getAccountDossierDescr

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.getAccountDossierVersion

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dossierCompDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.getBinarySetValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (updateCtx, block, byteNum, bitNum)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.getBlockCompDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (updateCtx, block)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.getBlockSize

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (updateCtx, block)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.getClanDossierDescr

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Clans and Team Play

### dossiers2.getClubDossierDescr

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.getDictBlockRecordValues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (updateCtx, block, keyFormat, valueFormat)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.getDossierVersion

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dossierCompDescr, versionFormat, latestVersion)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.getHeader

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (updateCtx)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.getNewBinarySetBlockValues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (layout, values)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.getNewStaticSizeBlockValues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (layoutWithFormat, defaults)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.getRated7x7DossierDescr

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.getStaticSizeBlockRecordValues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (updateCtx, block, recordsPacking)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.getTankmanDossierDescr

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### dossiers2.getTankmanDossierVersion

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dossierCompDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### dossiers2.getVehicleDossierDescr

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### dossiers2.getVehicleDossierVersion

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dossierCompDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### dossiers2.init

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.partial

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

### dossiers2.range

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

### dossiers2.range._newrange__getitem_slice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slce)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.range"
}

### dossiers2.range.count

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.range"
}

### dossiers2.range.index

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.range"
}

### dossiers2.range.start

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dossiers2.range"
}

### dossiers2.range.step

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dossiers2.range"
}

### dossiers2.range.stop

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dossiers2.range"
}

### dossiers2.removeBlock

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (updateCtx, block)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.removeRecords

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (updateCtx, block, recordsPacking)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.setBlockCompDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (updateCtx, block, blockCompDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.setStaticSizeBlockRecordValues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (updateCtx, block, recordsPacking, recordsValues)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.setVersion

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (updateCtx, version)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.singleton

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.updateBinaryBlockRecords

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (updateCtx, block, records)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.updateDictRecords

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (updateCtx, block, keyFormat, valueFormat, values)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.updateStaticSizeBlockRecords

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (updateCtx, block, records)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### dossiers2.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### dossiers2.xrange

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

### dossiers2.zip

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

### dossiers2.zip.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.zip"
}

## Relationships

- dossiers2.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dossiers2.Tuple - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- dossiers2.Tuple - **DECLARES_METHOD** -> dossiers2.Tuple._gorg (Runtime class dictionary)
- dossiers2.SerializableBlockDescr - **INHERITS** -> dossiers2.common.DossierBlocks.DossierBlockDescrInterface (Runtime class __bases__)
- dossiers2.SerializableBlockDescr - **DECLARES_METHOD** -> dossiers2.SerializableBlockDescr.clear (Runtime class dictionary)
- dossiers2.SerializableBlockDescr - **DECLARES_METHOD** -> dossiers2.SerializableBlockDescr.get (Runtime class dictionary)
- dossiers2.SerializableBlockDescr - **DECLARES_METHOD** -> dossiers2.SerializableBlockDescr.updateDossierCompDescr (Runtime class dictionary)
- dossiers2.SerializableBlockDescr - **DECLARES_METHOD** -> dossiers2.SerializableBlockDescr.expand (Runtime class dictionary)
- dossiers2.SerializableBlockDescr - **DECLARES_METHOD** -> dossiers2.SerializableBlockDescr.getChanges (Runtime class dictionary)
- dossiers2.array - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dossiers2.array - **DECLARES_METHOD** -> dossiers2.array.fromlist (Runtime class dictionary)
- dossiers2.array - **DECLARES_METHOD** -> dossiers2.array.tounicode (Runtime class dictionary)
- dossiers2.array - **DECLARES_METHOD** -> dossiers2.array.reverse (Runtime class dictionary)
- dossiers2.array - **DECLARES_METHOD** -> dossiers2.array.index (Runtime class dictionary)
- dossiers2.array - **DECLARES_METHOD** -> dossiers2.array.read (Runtime class dictionary)
- dossiers2.array - **DECLARES_METHOD** -> dossiers2.array.pop (Runtime class dictionary)
- dossiers2.array - **DECLARES_METHOD** -> dossiers2.array.tofile (Runtime class dictionary)
- dossiers2.array - **DECLARES_METHOD** -> dossiers2.array.tostring (Runtime class dictionary)
- dossiers2.array - **DECLARES_METHOD** -> dossiers2.array.remove (Runtime class dictionary)
- dossiers2.array - **DECLARES_METHOD** -> dossiers2.array.extend (Runtime class dictionary)
- dossiers2.array - **DECLARES_METHOD** -> dossiers2.array.fromunicode (Runtime class dictionary)
- dossiers2.array - **DECLARES_METHOD** -> dossiers2.array.append (Runtime class dictionary)
- dossiers2.array - **DECLARES_METHOD** -> dossiers2.array.count (Runtime class dictionary)
- dossiers2.array - **DECLARES_METHOD** -> dossiers2.array.buffer_info (Runtime class dictionary)
- dossiers2.array - **DECLARES_METHOD** -> dossiers2.array.fromstring (Runtime class dictionary)
- dossiers2.array - **DECLARES_METHOD** -> dossiers2.array.insert (Runtime class dictionary)
- dossiers2.array - **DECLARES_METHOD** -> dossiers2.array.write (Runtime class dictionary)
- dossiers2.array - **DECLARES_METHOD** -> dossiers2.array.tolist (Runtime class dictionary)
- dossiers2.array - **DECLARES_METHOD** -> dossiers2.array.byteswap (Runtime class dictionary)
- dossiers2.array - **DECLARES_METHOD** -> dossiers2.array.fromfile (Runtime class dictionary)
- dossiers2 - **IMPORTS** -> struct (Runtime module namespace reference)
- dossiers2.zip - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dossiers2.zip - **DECLARES_METHOD** -> dossiers2.zip.next (Runtime class dictionary)
- dossiers2.SerializableBlockBuilder - **INHERITS** -> dossiers2.common.DossierBlockBuilders.IBlockBuilderWithRecordsLayout (Runtime class __bases__)
- dossiers2.SerializableBlockBuilder - **DECLARES_METHOD** -> dossiers2.SerializableBlockBuilder.build (Runtime class dictionary)
- dossiers2 - **IMPORTS** -> dossiers2.custom (Runtime module namespace reference)
- dossiers2.Callable - **INHERITS** -> _abcoll.Callable (Runtime class __bases__)
- dossiers2.Callable - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dossiers2.Callable - **DECLARES_METHOD** -> dossiers2.Callable._gorg (Runtime class dictionary)
- dossiers2.xrange - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dossiers2.VersionUpdaterBase - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dossiers2.VersionUpdaterBase - **DECLARES_METHOD** -> dossiers2.VersionUpdaterBase._VersionUpdaterBase__buildUpdaters (Runtime class dictionary)
- dossiers2.VersionUpdaterBase - **DECLARES_METHOD** -> dossiers2.VersionUpdaterBase._updateToLatestVersion (Runtime class dictionary)
- dossiers2.VersionUpdaterBase - **DECLARES_PROPERTY** -> dossiers2.VersionUpdaterBase.latestVersion (Runtime property descriptor)
- dossiers2.VersionUpdaterBase - **DECLARES_METHOD** -> dossiers2.VersionUpdaterBase._VersionUpdaterBase__getUpdaters (Runtime class dictionary)
- dossiers2.DossierBlockDescrInterface - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dossiers2.DossierBlockDescrInterface - **DECLARES_METHOD** -> dossiers2.DossierBlockDescrInterface.updateDossierCompDescr (Runtime class dictionary)
- dossiers2.DossierBlockDescrInterface - **DECLARES_METHOD** -> dossiers2.DossierBlockDescrInterface.getChanges (Runtime class dictionary)
- dossiers2.DossierBlockDescrInterface - **DECLARES_METHOD** -> dossiers2.DossierBlockDescrInterface.clear (Runtime class dictionary)
- dossiers2.DossierBlockDescrInterface - **DECLARES_METHOD** -> dossiers2.DossierBlockDescrInterface.expand (Runtime class dictionary)
- dossiers2 - **IMPORTS** -> typing (Runtime module namespace reference)
- dossiers2.IBlockBuilderWithRecordsLayout - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dossiers2.IBlockBuilderWithRecordsLayout - **DECLARES_METHOD** -> dossiers2.IBlockBuilderWithRecordsLayout.build (Runtime class dictionary)
- dossiers2 - **IMPORTS** -> dossiers2.ui (Runtime module namespace reference)
- dossiers2.BinarySetDossierBlockDescr - **INHERITS** -> dossiers2.common.DossierBlocks.DossierBlockDescrInterface (Runtime class __bases__)
- dossiers2.BinarySetDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.BinarySetDossierBlockDescr.expand (Runtime class dictionary)
- dossiers2.BinarySetDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.BinarySetDossierBlockDescr._BinarySetDossierBlockDescr__unpack (Runtime class dictionary)
- dossiers2.BinarySetDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.BinarySetDossierBlockDescr._BinarySetDossierBlockDescr__cleanEmptyBytes (Runtime class dictionary)
- dossiers2.BinarySetDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.BinarySetDossierBlockDescr._BinarySetDossierBlockDescr__toSet (Runtime class dictionary)
- dossiers2.BinarySetDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.BinarySetDossierBlockDescr._BinarySetDossierBlockDescr__findSizeDiff (Runtime class dictionary)
- dossiers2.BinarySetDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.BinarySetDossierBlockDescr.clear (Runtime class dictionary)
- dossiers2.BinarySetDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.BinarySetDossierBlockDescr.remove (Runtime class dictionary)
- dossiers2.BinarySetDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.BinarySetDossierBlockDescr.add (Runtime class dictionary)
- dossiers2.BinarySetDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.BinarySetDossierBlockDescr.updateDossierCompDescr (Runtime class dictionary)
- dossiers2.BinarySetDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.BinarySetDossierBlockDescr.getChanges (Runtime class dictionary)
- dossiers2.ComponentBinSerializer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dossiers2.ComponentBinSerializer - **DECLARES_METHOD** -> dossiers2.ComponentBinSerializer.serialize (Runtime class dictionary)
- dossiers2.ComponentBinSerializer - **DECLARES_METHOD** -> dossiers2.ComponentBinSerializer._ComponentBinSerializer__serializeString (Runtime class dictionary)
- dossiers2.ComponentBinSerializer - **DECLARES_METHOD** -> dossiers2.ComponentBinSerializer._ComponentBinSerializer__serializeCustomType (Runtime class dictionary)
- dossiers2.ComponentBinSerializer - **DECLARES_METHOD** -> dossiers2.ComponentBinSerializer._ComponentBinSerializer__serializeArray (Runtime class dictionary)
- dossiers2.ComponentBinSerializer - **DECLARES_METHOD** -> dossiers2.ComponentBinSerializer._ComponentBinSerializer__serialize (Runtime class dictionary)
- dossiers2 - **EXPOSES_RUNTIME_INSTANCE** -> dossiers2.custom.updaters.ClanDossierVersionUpdater (Instance found in module global namespace)
- dossiers2.BinarySetDossierBlockBuilder - **INHERITS** -> dossiers2.common.DossierBlockBuilders.IBlockBuilderWithRecordsLayout (Runtime class __bases__)
- dossiers2.BinarySetDossierBlockBuilder - **DECLARES_METHOD** -> dossiers2.BinarySetDossierBlockBuilder.build (Runtime class dictionary)
- dossiers2.BinarySetDossierBlockBuilder - **DECLARES_METHOD** -> dossiers2.BinarySetDossierBlockBuilder._BinarySetDossierBlockBuilder__buildValueToPosition (Runtime class dictionary)
- dossiers2 - **IMPORTS** -> dossiers2.common (Runtime module namespace reference)
- dossiers2.Iterable - **INHERITS** -> _abcoll.Iterable (Runtime class __bases__)
- dossiers2.Iterable - **INHERITS** -> typing.Generic (Runtime class __bases__)
- dossiers2.Iterable - **DECLARES_METHOD** -> dossiers2.Iterable._gorg (Runtime class dictionary)
- dossiers2.Dict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- dossiers2.Dict - **INHERITS** -> typing.MutableMapping (Runtime class __bases__)
- dossiers2.Dict - **DECLARES_METHOD** -> dossiers2.Dict._gorg (Runtime class dictionary)
- dossiers2 - **EXPOSES_RUNTIME_INSTANCE** -> dossiers2.custom.updaters.Rated7x7DossierVersionUpdater (Instance found in module global namespace)
- dossiers2.ListDossierBlockDescr - **INHERITS** -> dossiers2.common.DossierBlocks.DossierBlockDescrInterface (Runtime class __bases__)
- dossiers2.ListDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.ListDossierBlockDescr.append (Runtime class dictionary)
- dossiers2.ListDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.ListDossierBlockDescr.count (Runtime class dictionary)
- dossiers2.ListDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.ListDossierBlockDescr.extend (Runtime class dictionary)
- dossiers2.ListDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.ListDossierBlockDescr._ListDossierBlockDescr__unpack (Runtime class dictionary)
- dossiers2.ListDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.ListDossierBlockDescr.remove (Runtime class dictionary)
- dossiers2.ListDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.ListDossierBlockDescr.updateDossierCompDescr (Runtime class dictionary)
- dossiers2.ListDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.ListDossierBlockDescr.expand (Runtime class dictionary)
- dossiers2.ListDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.ListDossierBlockDescr.clear (Runtime class dictionary)
- dossiers2.ListDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.ListDossierBlockDescr.getChanges (Runtime class dictionary)
- dossiers2.DictBlockBuilder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dossiers2.DictBlockBuilder - **DECLARES_METHOD** -> dossiers2.DictBlockBuilder.build (Runtime class dictionary)
- dossiers2 - **EXPOSES_RUNTIME_INSTANCE** -> dossiers2.custom.updaters.VehicleDossierVersionUpdater (Instance found in module global namespace)
- dossiers2 - **EXPOSES_RUNTIME_INSTANCE** -> dossiers2.custom.updaters.TankmanDossierVersionUpdater (Instance found in module global namespace)
- dossiers2.Type - **INHERITS** -> typing.Generic (Runtime class __bases__)
- dossiers2.Type - **DECLARES_METHOD** -> dossiers2.Type._gorg (Runtime class dictionary)
- dossiers2.SerializableComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dossiers2.SerializableComponent - **DECLARES_METHOD** -> dossiers2.SerializableComponent.weak_eq (Runtime class dictionary)
- dossiers2.SerializableComponent - **DECLARES_METHOD** -> dossiers2.SerializableComponent.to_dict (Runtime class dictionary)
- dossiers2.SerializableComponent - **DECLARES_METHOD** -> dossiers2.SerializableComponent._SerializableComponent__writeStr (Runtime class dictionary)
- dossiers2.SerializableComponent - **DECLARES_METHOD** -> dossiers2.SerializableComponent.isFilled (Runtime class dictionary)
- dossiers2.SerializableComponent - **DECLARES_METHOD** -> dossiers2.SerializableComponent.copy (Runtime class dictionary)
- dossiers2.SerializableComponent - **DECLARES_METHOD** -> dossiers2.SerializableComponent._SerializableComponent__eq (Runtime class dictionary)
- dossiers2.range - **INHERITS** -> _abcoll.Sequence (Runtime class __bases__)
- dossiers2.range - **DECLARES_METHOD** -> dossiers2.range.count (Runtime class dictionary)
- dossiers2.range - **DECLARES_METHOD** -> dossiers2.range.index (Runtime class dictionary)
- dossiers2.range - **DECLARES_PROPERTY** -> dossiers2.range.stop (Runtime property descriptor)
- dossiers2.range - **DECLARES_PROPERTY** -> dossiers2.range.start (Runtime property descriptor)
- dossiers2.range - **DECLARES_PROPERTY** -> dossiers2.range.step (Runtime property descriptor)
- dossiers2.range - **DECLARES_METHOD** -> dossiers2.range._newrange__getitem_slice (Runtime class dictionary)
- dossiers2.ListBlockBuilder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dossiers2.ListBlockBuilder - **DECLARES_METHOD** -> dossiers2.ListBlockBuilder.build (Runtime class dictionary)
- dossiers2.StaticDossierBlockDescr - **INHERITS** -> dossiers2.common.DossierBlocks.DossierBlockDescrInterface (Runtime class __bases__)
- dossiers2.StaticDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.StaticDossierBlockDescr.clear (Runtime class dictionary)
- dossiers2.StaticDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.StaticDossierBlockDescr.get (Runtime class dictionary)
- dossiers2.StaticDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.StaticDossierBlockDescr._StaticDossierBlockDescr__getValuesForPacking (Runtime class dictionary)
- dossiers2.StaticDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.StaticDossierBlockDescr.updateDossierCompDescr (Runtime class dictionary)
- dossiers2.StaticDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.StaticDossierBlockDescr.expand (Runtime class dictionary)
- dossiers2.StaticDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.StaticDossierBlockDescr.getChanges (Runtime class dictionary)
- dossiers2 - **IMPORTS** -> dossiers2 (Runtime module namespace reference)
- dossiers2 - **IMPORTS** -> dossiers2.custom.updaters (Runtime module namespace reference)
- dossiers2 - **EXPOSES_RUNTIME_INSTANCE** -> dossiers2.custom.updaters.ClubDossierVersionUpdater (Instance found in module global namespace)
- dossiers2.List - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- dossiers2.List - **INHERITS** -> typing.MutableSequence (Runtime class __bases__)
- dossiers2.List - **DECLARES_METHOD** -> dossiers2.List._gorg (Runtime class dictionary)
- dossiers2 - **IMPORTS** -> time (Runtime module namespace reference)
- dossiers2.DictDossierBlockDescr - **INHERITS** -> dossiers2.common.DossierBlocks.DossierBlockDescrInterface (Runtime class __bases__)
- dossiers2.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.DictDossierBlockDescr.get (Runtime class dictionary)
- dossiers2.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.DictDossierBlockDescr.keys (Runtime class dictionary)
- dossiers2.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.DictDossierBlockDescr.pop (Runtime class dictionary)
- dossiers2.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.DictDossierBlockDescr.iteritems (Runtime class dictionary)
- dossiers2.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.DictDossierBlockDescr.iterkeys (Runtime class dictionary)
- dossiers2.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.DictDossierBlockDescr.setdefault (Runtime class dictionary)
- dossiers2.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.DictDossierBlockDescr.items (Runtime class dictionary)
- dossiers2.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.DictDossierBlockDescr.clear (Runtime class dictionary)
- dossiers2.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.DictDossierBlockDescr._DictDossierBlockDescr__unpack (Runtime class dictionary)
- dossiers2.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.DictDossierBlockDescr.values (Runtime class dictionary)
- dossiers2.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.DictDossierBlockDescr.expand (Runtime class dictionary)
- dossiers2.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.DictDossierBlockDescr.itervalues (Runtime class dictionary)
- dossiers2.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.DictDossierBlockDescr.updateDossierCompDescr (Runtime class dictionary)
- dossiers2.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.DictDossierBlockDescr.getChanges (Runtime class dictionary)
- dossiers2 - **IMPORTS** -> sys (Runtime module namespace reference)
- dossiers2 - **EXPOSES_RUNTIME_INSTANCE** -> dossiers2.custom.updaters.AccountDossierVersionUpdater (Instance found in module global namespace)
- dossiers2.DossierBuilder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dossiers2.DossierBuilder - **DECLARES_METHOD** -> dossiers2.DossierBuilder.build (Runtime class dictionary)
- dossiers2 - **IMPORTS** -> weakref (Runtime module namespace reference)
- dossiers2.DossierVersionUpdaterBase - **INHERITS** -> VersionUpdater.VersionUpdaterBase (Runtime class __bases__)
- dossiers2.DossierVersionUpdaterBase - **DECLARES_METHOD** -> dossiers2.DossierVersionUpdaterBase.updateVersion (Runtime class dictionary)
- dossiers2.StaticSizeBlockBuilder - **INHERITS** -> dossiers2.common.DossierBlockBuilders.IBlockBuilderWithRecordsLayout (Runtime class __bases__)
- dossiers2.StaticSizeBlockBuilder - **DECLARES_METHOD** -> dossiers2.StaticSizeBlockBuilder.build (Runtime class dictionary)