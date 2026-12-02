# dossiers2.custom.builders

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/dossiers2.custom.builders
- **Objects:** 199
- **Updated:** 2026-12-02 10:58:53

## Objects

### dossiers2.custom.builders

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/dossiers2/custom/builders.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 117, 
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
    "_initializeNewDossier", 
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
    "updateBinaryBlockRecords", 
    "updateDictRecords", 
    "updateStaticSizeBlockRecords", 
    "vehicleDossierLayout", 
    "viewitems", 
    "viewvalues", 
    "weakref", 
    "xrange", 
    "zip"
  ]
}

### dossiers2.custom.builders.ACCOUNT_DOSSIER_UPDATE_FUNCTION_TEMPLATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

__updateFromAccountDossier%d

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### dossiers2.custom.builders.ACCOUNT_DOSSIER_VERSION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

172

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### dossiers2.custom.builders.AccountDossierVersionUpdater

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

### dossiers2.custom.builders.Any

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.custom.builders.BLOCK_SIZE_RECORD_FORMAT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

H

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### dossiers2.custom.builders.BinarySetDossierBlockBuilder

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

### dossiers2.custom.builders.BinarySetDossierBlockBuilder._BinarySetDossierBlockBuilder__buildValueToPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, valueNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.BinarySetDossierBlockBuilder"
}

### dossiers2.custom.builders.BinarySetDossierBlockBuilder.build

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.BinarySetDossierBlockBuilder"
}

### dossiers2.custom.builders.BinarySetDossierBlockDescr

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

### dossiers2.custom.builders.BinarySetDossierBlockDescr._BinarySetDossierBlockDescr__cleanEmptyBytes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.BinarySetDossierBlockDescr"
}

### dossiers2.custom.builders.BinarySetDossierBlockDescr._BinarySetDossierBlockDescr__findSizeDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.BinarySetDossierBlockDescr"
}

### dossiers2.custom.builders.BinarySetDossierBlockDescr._BinarySetDossierBlockDescr__toSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.BinarySetDossierBlockDescr"
}

### dossiers2.custom.builders.BinarySetDossierBlockDescr._BinarySetDossierBlockDescr__unpack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, packedStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.BinarySetDossierBlockDescr"
}

### dossiers2.custom.builders.BinarySetDossierBlockDescr.add

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.BinarySetDossierBlockDescr"
}

### dossiers2.custom.builders.BinarySetDossierBlockDescr.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.BinarySetDossierBlockDescr"
}

### dossiers2.custom.builders.BinarySetDossierBlockDescr.expand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.BinarySetDossierBlockDescr"
}

### dossiers2.custom.builders.BinarySetDossierBlockDescr.getChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.BinarySetDossierBlockDescr"
}

### dossiers2.custom.builders.BinarySetDossierBlockDescr.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.BinarySetDossierBlockDescr"
}

### dossiers2.custom.builders.BinarySetDossierBlockDescr.updateDossierCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossierCompDescrArray, offset, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.BinarySetDossierBlockDescr"
}

### dossiers2.custom.builders.CLAN_DOSSIER_UPDATE_FUNCTION_TEMPLATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

__updateFromClanDossier%d

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Clans and Team Play

### dossiers2.custom.builders.CLAN_DOSSIER_VERSION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Clans and Team Play

### dossiers2.custom.builders.CLUB_DOSSIER_UPDATE_FUNCTION_TEMPLATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

__updateFromClubDossier%d

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### dossiers2.custom.builders.CLUB_DOSSIER_VERSION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### dossiers2.custom.builders.Callable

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

### dossiers2.custom.builders.Callable._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.Callable"
}

**Additional Topics:** Client-Server Communication, Python API and Object Model

### dossiers2.custom.builders.ClanDossierVersionUpdater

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

### dossiers2.custom.builders.ClubDossierVersionUpdater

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

### dossiers2.custom.builders.ComponentBinSerializer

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

### dossiers2.custom.builders.ComponentBinSerializer._ComponentBinSerializer__serialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, itemType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.ComponentBinSerializer"
}

**Additional Topics:** Entities and Components, User Interface

### dossiers2.custom.builders.ComponentBinSerializer._ComponentBinSerializer__serializeArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, itemType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.ComponentBinSerializer"
}

**Additional Topics:** Entities and Components, User Interface

### dossiers2.custom.builders.ComponentBinSerializer._ComponentBinSerializer__serializeCustomType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, obj)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.ComponentBinSerializer"
}

**Additional Topics:** Entities and Components, User Interface

### dossiers2.custom.builders.ComponentBinSerializer._ComponentBinSerializer__serializeString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.ComponentBinSerializer"
}

**Additional Topics:** Entities and Components, User Interface

### dossiers2.custom.builders.ComponentBinSerializer.serialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, target)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.ComponentBinSerializer"
}

**Additional Topics:** Entities and Components, User Interface

### dossiers2.custom.builders.DOSSIER_TYPE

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

### dossiers2.custom.builders.Dict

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

### dossiers2.custom.builders.Dict._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.Dict"
}

### dossiers2.custom.builders.DictBlockBuilder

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

### dossiers2.custom.builders.DictBlockBuilder.build

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.DictBlockBuilder"
}

### dossiers2.custom.builders.DictDossierBlockDescr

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

### dossiers2.custom.builders.DictDossierBlockDescr._DictDossierBlockDescr__unpack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.DictDossierBlockDescr"
}

### dossiers2.custom.builders.DictDossierBlockDescr.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.DictDossierBlockDescr"
}

### dossiers2.custom.builders.DictDossierBlockDescr.expand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.DictDossierBlockDescr"
}

### dossiers2.custom.builders.DictDossierBlockDescr.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.DictDossierBlockDescr"
}

### dossiers2.custom.builders.DictDossierBlockDescr.getChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.DictDossierBlockDescr"
}

### dossiers2.custom.builders.DictDossierBlockDescr.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.DictDossierBlockDescr"
}

### dossiers2.custom.builders.DictDossierBlockDescr.iteritems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.DictDossierBlockDescr"
}

### dossiers2.custom.builders.DictDossierBlockDescr.iterkeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.DictDossierBlockDescr"
}

### dossiers2.custom.builders.DictDossierBlockDescr.itervalues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.DictDossierBlockDescr"
}

### dossiers2.custom.builders.DictDossierBlockDescr.keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.DictDossierBlockDescr"
}

### dossiers2.custom.builders.DictDossierBlockDescr.pop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.DictDossierBlockDescr"
}

### dossiers2.custom.builders.DictDossierBlockDescr.setdefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, default)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.DictDossierBlockDescr"
}

### dossiers2.custom.builders.DictDossierBlockDescr.updateDossierCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossierCompDescrArray, offset, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.DictDossierBlockDescr"
}

### dossiers2.custom.builders.DictDossierBlockDescr.values

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.DictDossierBlockDescr"
}

### dossiers2.custom.builders.DossierBlockDescrInterface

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

### dossiers2.custom.builders.DossierBlockDescrInterface.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.DossierBlockDescrInterface"
}

### dossiers2.custom.builders.DossierBlockDescrInterface.expand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.DossierBlockDescrInterface"
}

### dossiers2.custom.builders.DossierBlockDescrInterface.getChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.DossierBlockDescrInterface"
}

### dossiers2.custom.builders.DossierBlockDescrInterface.updateDossierCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossierCompDescrArray, offset, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.DossierBlockDescrInterface"
}

### dossiers2.custom.builders.DossierBuilder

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

### dossiers2.custom.builders.DossierBuilder.build

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.DossierBuilder"
}

### dossiers2.custom.builders.DossierVersionUpdaterBase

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

### dossiers2.custom.builders.DossierVersionUpdaterBase.updateVersion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentVersion, compDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.DossierVersionUpdaterBase"
}

### dossiers2.custom.builders.IBlockBuilderWithRecordsLayout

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

### dossiers2.custom.builders.IBlockBuilderWithRecordsLayout.build

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.IBlockBuilderWithRecordsLayout"
}

### dossiers2.custom.builders.Iterable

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

### dossiers2.custom.builders.Iterable._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.Iterable"
}

### dossiers2.custom.builders.LOG_DEBUG_DEV

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### dossiers2.custom.builders.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.custom.builders.List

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

### dossiers2.custom.builders.List._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.List"
}

### dossiers2.custom.builders.ListBlockBuilder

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

### dossiers2.custom.builders.ListBlockBuilder.build

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.ListBlockBuilder"
}

### dossiers2.custom.builders.ListDossierBlockDescr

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

### dossiers2.custom.builders.ListDossierBlockDescr._ListDossierBlockDescr__unpack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.ListDossierBlockDescr"
}

### dossiers2.custom.builders.ListDossierBlockDescr.append

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.ListDossierBlockDescr"
}

### dossiers2.custom.builders.ListDossierBlockDescr.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.ListDossierBlockDescr"
}

### dossiers2.custom.builders.ListDossierBlockDescr.count

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.ListDossierBlockDescr"
}

### dossiers2.custom.builders.ListDossierBlockDescr.expand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.ListDossierBlockDescr"
}

### dossiers2.custom.builders.ListDossierBlockDescr.extend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.ListDossierBlockDescr"
}

### dossiers2.custom.builders.ListDossierBlockDescr.getChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.ListDossierBlockDescr"
}

### dossiers2.custom.builders.ListDossierBlockDescr.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.ListDossierBlockDescr"
}

### dossiers2.custom.builders.ListDossierBlockDescr.updateDossierCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossierCompDescrArray, offset, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.ListDossierBlockDescr"
}

### dossiers2.custom.builders.RATED7X7_DOSSIER_UPDATE_FUNCTION_TEMPLATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

__updateFromRated7x7Dossier%d

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### dossiers2.custom.builders.RATED7X7_DOSSIER_VERSION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### dossiers2.custom.builders.Rated7x7DossierVersionUpdater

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

### dossiers2.custom.builders.SerializableBlockBuilder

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

### dossiers2.custom.builders.SerializableBlockBuilder.build

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.SerializableBlockBuilder"
}

### dossiers2.custom.builders.SerializableBlockDescr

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

### dossiers2.custom.builders.SerializableBlockDescr.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.SerializableBlockDescr"
}

### dossiers2.custom.builders.SerializableBlockDescr.expand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.SerializableBlockDescr"
}

### dossiers2.custom.builders.SerializableBlockDescr.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.SerializableBlockDescr"
}

### dossiers2.custom.builders.SerializableBlockDescr.getChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.SerializableBlockDescr"
}

### dossiers2.custom.builders.SerializableBlockDescr.updateDossierCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossierCompDescrArray, offset, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.SerializableBlockDescr"
}

### dossiers2.custom.builders.SerializableComponent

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

### dossiers2.custom.builders.SerializableComponent._SerializableComponent__eq

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other, ignoreFlags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.SerializableComponent"
}

**Additional Topics:** Entities and Components, User Interface

### dossiers2.custom.builders.SerializableComponent._SerializableComponent__writeStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stream)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.SerializableComponent"
}

**Additional Topics:** Entities and Components, User Interface

### dossiers2.custom.builders.SerializableComponent.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.SerializableComponent"
}

**Additional Topics:** Entities and Components, User Interface

### dossiers2.custom.builders.SerializableComponent.isFilled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.SerializableComponent"
}

**Additional Topics:** Entities and Components, User Interface

### dossiers2.custom.builders.SerializableComponent.to_dict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.SerializableComponent"
}

**Additional Topics:** Entities and Components, User Interface

### dossiers2.custom.builders.SerializableComponent.weak_eq

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.SerializableComponent"
}

**Additional Topics:** Entities and Components, User Interface

### dossiers2.custom.builders.SerializableComponentChildType

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface

### dossiers2.custom.builders.StaticDossierBlockDescr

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

### dossiers2.custom.builders.StaticDossierBlockDescr._StaticDossierBlockDescr__getValuesForPacking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.StaticDossierBlockDescr"
}

### dossiers2.custom.builders.StaticDossierBlockDescr.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.StaticDossierBlockDescr"
}

### dossiers2.custom.builders.StaticDossierBlockDescr.expand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.StaticDossierBlockDescr"
}

### dossiers2.custom.builders.StaticDossierBlockDescr.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.StaticDossierBlockDescr"
}

### dossiers2.custom.builders.StaticDossierBlockDescr.getChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.StaticDossierBlockDescr"
}

### dossiers2.custom.builders.StaticDossierBlockDescr.updateDossierCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dossierCompDescrArray, offset, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.StaticDossierBlockDescr"
}

### dossiers2.custom.builders.StaticSizeBlockBuilder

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

### dossiers2.custom.builders.StaticSizeBlockBuilder.build

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.StaticSizeBlockBuilder"
}

### dossiers2.custom.builders.TANKMAN_DOSSIER_UPDATE_FUNCTION_TEMPLATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

__updateFromTankmanDossier%d

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Vehicles

### dossiers2.custom.builders.TANKMAN_DOSSIER_VERSION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

66

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Vehicles

### dossiers2.custom.builders.TYPE_BLOCK_BUILDER

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.custom.builders.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### dossiers2.custom.builders.TankmanDossierVersionUpdater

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

### dossiers2.custom.builders.Tuple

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

### dossiers2.custom.builders.Tuple._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.Tuple"
}

### dossiers2.custom.builders.Type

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

### dossiers2.custom.builders.Type._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.Type"
}

### dossiers2.custom.builders.Union

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.custom.builders.VEHICLE_DOSSIER_MINIMAL_SUPPORTED_VERSION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

64

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Vehicles

### dossiers2.custom.builders.VEHICLE_DOSSIER_UPDATE_FUNCTION_TEMPLATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

__updateFromVehicleDossier%d

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Vehicles

### dossiers2.custom.builders.VEHICLE_DOSSIER_VERSION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

117

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Vehicles

### dossiers2.custom.builders.VERSION_RECORD_FORMAT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

H

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### dossiers2.custom.builders.VehicleDossierVersionUpdater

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

### dossiers2.custom.builders.VersionUpdaterBase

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

### dossiers2.custom.builders.VersionUpdaterBase._VersionUpdaterBase__buildUpdaters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.VersionUpdaterBase"
}

### dossiers2.custom.builders.VersionUpdaterBase._VersionUpdaterBase__getUpdaters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, startVersion)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.VersionUpdaterBase"
}

### dossiers2.custom.builders.VersionUpdaterBase._updateToLatestVersion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, versionOrGetter, checkerForCallback, logID, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.VersionUpdaterBase"
}

### dossiers2.custom.builders.VersionUpdaterBase.latestVersion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dossiers2.custom.builders.VersionUpdaterBase"
}

### dossiers2.custom.builders._initializeNewDossier

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dossierType, dossier)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.custom.builders.addBlock

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.custom.builders.addRecords

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (updateCtx, block, recordFormats, defaults)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.custom.builders.addSeasonRecord

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (updateCtx, seasonKey, fields, values)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.custom.builders.archiveCutSeasons

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (archiveName, seasonsNumber, ctx)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** File System and Packages

### dossiers2.custom.builders.archiveMaxSeasons

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (archiveName, seasonsNumber, ctx, maxSeasonsPacking)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** File System and Packages

### dossiers2.custom.builders.archiveSeasons

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (archiveName, seasonsNumber, ctx, seasonsPacking, seasonsNewPacking)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** File System and Packages

### dossiers2.custom.builders.array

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

### dossiers2.custom.builders.array.append

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

append(x)

Append new value x to the end of the array.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.array"
}

### dossiers2.custom.builders.array.buffer_info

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
  "owner_class": "dossiers2.custom.builders.array"
}

**Additional Topics:** XML and Game Configuration

### dossiers2.custom.builders.array.byteswap

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

byteswap()

Byteswap all items of the array.  If the items in the array are not 1, 2,
4, or 8 bytes in size, RuntimeError is raised.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.array"
}

### dossiers2.custom.builders.array.count

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

count(x)

Return number of occurrences of x in the array.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.array"
}

### dossiers2.custom.builders.array.extend

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

extend(array or iterable)

 Append items to the end of the array.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.array"
}

### dossiers2.custom.builders.array.fromfile

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

fromfile(f, n)

Read n objects from the file object f and append them to the end of the
array.  Also called as read.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.array"
}

**Additional Topics:** Client-Server Communication

### dossiers2.custom.builders.array.fromlist

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

fromlist(list)

Append items to array from list.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.array"
}

### dossiers2.custom.builders.array.fromstring

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

fromstring(string)

Appends items from the string, interpreting it as an array of machine
values,as if it had been read from a file using the fromfile() method).

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.array"
}

### dossiers2.custom.builders.array.fromunicode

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
  "owner_class": "dossiers2.custom.builders.array"
}

**Additional Topics:** Localization and Text

### dossiers2.custom.builders.array.index

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

index(x)

Return index of first occurrence of x in the array.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.array"
}

### dossiers2.custom.builders.array.insert

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

insert(i,x)

Insert a new item x into the array before position i.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.array"
}

### dossiers2.custom.builders.array.pop

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

pop([i])

Return the i-th element and delete it from the array. i defaults to -1.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.array"
}

### dossiers2.custom.builders.array.read

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

fromfile(f, n)

Read n objects from the file object f and append them to the end of the
array.  Also called as read.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.array"
}

**Additional Topics:** Client-Server Communication

### dossiers2.custom.builders.array.remove

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

remove(x)

Remove the first occurrence of x in the array.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.array"
}

### dossiers2.custom.builders.array.reverse

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

reverse()

Reverse the order of the items in the array.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.array"
}

### dossiers2.custom.builders.array.tofile

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tofile(f)

Write all items (as machine values) to the file object f.  Also called as
write.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.array"
}

**Additional Topics:** Client-Server Communication

### dossiers2.custom.builders.array.tolist

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tolist() -> list

Convert array to an ordinary list with the same items.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.array"
}

### dossiers2.custom.builders.array.tostring

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tostring() -> string

Convert the array to an array of machine values and return the string
representation.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.array"
}

### dossiers2.custom.builders.array.tounicode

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
  "owner_class": "dossiers2.custom.builders.array"
}

**Additional Topics:** Localization and Text

### dossiers2.custom.builders.array.write

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tofile(f)

Write all items (as machine values) to the file object f.  Also called as
write.

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.array"
}

**Additional Topics:** Client-Server Communication

### dossiers2.custom.builders.getAccountDossierDescr

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.custom.builders.getAccountDossierVersion

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dossierCompDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.custom.builders.getBinarySetValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (updateCtx, block, byteNum, bitNum)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.custom.builders.getBlockCompDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (updateCtx, block)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.custom.builders.getBlockSize

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (updateCtx, block)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.custom.builders.getClanDossierDescr

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Clans and Team Play

### dossiers2.custom.builders.getClubDossierDescr

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.custom.builders.getDictBlockRecordValues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (updateCtx, block, keyFormat, valueFormat)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.custom.builders.getDossierVersion

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dossierCompDescr, versionFormat, latestVersion)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.custom.builders.getHeader

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (updateCtx)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.custom.builders.getNewBinarySetBlockValues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (layout, values)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.custom.builders.getNewStaticSizeBlockValues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (layoutWithFormat, defaults)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.custom.builders.getRated7x7DossierDescr

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.custom.builders.getStaticSizeBlockRecordValues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (updateCtx, block, recordsPacking)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.custom.builders.getTankmanDossierDescr

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### dossiers2.custom.builders.getTankmanDossierVersion

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dossierCompDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### dossiers2.custom.builders.getVehicleDossierDescr

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### dossiers2.custom.builders.getVehicleDossierVersion

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dossierCompDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### dossiers2.custom.builders.partial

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

### dossiers2.custom.builders.range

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

### dossiers2.custom.builders.range._newrange__getitem_slice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slce)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.range"
}

### dossiers2.custom.builders.range.count

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.range"
}

### dossiers2.custom.builders.range.index

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.range"
}

### dossiers2.custom.builders.range.start

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dossiers2.custom.builders.range"
}

### dossiers2.custom.builders.range.step

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dossiers2.custom.builders.range"
}

### dossiers2.custom.builders.range.stop

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dossiers2.custom.builders.range"
}

### dossiers2.custom.builders.removeBlock

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (updateCtx, block)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.custom.builders.removeRecords

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (updateCtx, block, recordsPacking)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.custom.builders.setBlockCompDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (updateCtx, block, blockCompDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.custom.builders.setStaticSizeBlockRecordValues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (updateCtx, block, recordsPacking, recordsValues)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.custom.builders.setVersion

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (updateCtx, version)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.custom.builders.singleton

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.custom.builders.updateBinaryBlockRecords

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (updateCtx, block, records)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.custom.builders.updateDictRecords

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (updateCtx, block, keyFormat, valueFormat, values)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.custom.builders.updateStaticSizeBlockRecords

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (updateCtx, block, records)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.custom.builders.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### dossiers2.custom.builders.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### dossiers2.custom.builders.xrange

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

### dossiers2.custom.builders.zip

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

### dossiers2.custom.builders.zip.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.builders.zip"
}

## Relationships

- dossiers2.custom.builders.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dossiers2.custom.builders - **EXPOSES_RUNTIME_INSTANCE** -> dossiers2.custom.updaters.TankmanDossierVersionUpdater (Instance found in module global namespace)
- dossiers2.custom.builders.SerializableBlockDescr - **INHERITS** -> dossiers2.common.DossierBlocks.DossierBlockDescrInterface (Runtime class __bases__)
- dossiers2.custom.builders.SerializableBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.builders.SerializableBlockDescr.clear (Runtime class dictionary)
- dossiers2.custom.builders.SerializableBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.builders.SerializableBlockDescr.get (Runtime class dictionary)
- dossiers2.custom.builders.SerializableBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.builders.SerializableBlockDescr.updateDossierCompDescr (Runtime class dictionary)
- dossiers2.custom.builders.SerializableBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.builders.SerializableBlockDescr.expand (Runtime class dictionary)
- dossiers2.custom.builders.SerializableBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.builders.SerializableBlockDescr.getChanges (Runtime class dictionary)
- dossiers2.custom.builders.array - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dossiers2.custom.builders.array - **DECLARES_METHOD** -> dossiers2.custom.builders.array.fromlist (Runtime class dictionary)
- dossiers2.custom.builders.array - **DECLARES_METHOD** -> dossiers2.custom.builders.array.tounicode (Runtime class dictionary)
- dossiers2.custom.builders.array - **DECLARES_METHOD** -> dossiers2.custom.builders.array.reverse (Runtime class dictionary)
- dossiers2.custom.builders.array - **DECLARES_METHOD** -> dossiers2.custom.builders.array.index (Runtime class dictionary)
- dossiers2.custom.builders.array - **DECLARES_METHOD** -> dossiers2.custom.builders.array.read (Runtime class dictionary)
- dossiers2.custom.builders.array - **DECLARES_METHOD** -> dossiers2.custom.builders.array.pop (Runtime class dictionary)
- dossiers2.custom.builders.array - **DECLARES_METHOD** -> dossiers2.custom.builders.array.tofile (Runtime class dictionary)
- dossiers2.custom.builders.array - **DECLARES_METHOD** -> dossiers2.custom.builders.array.tostring (Runtime class dictionary)
- dossiers2.custom.builders.array - **DECLARES_METHOD** -> dossiers2.custom.builders.array.remove (Runtime class dictionary)
- dossiers2.custom.builders.array - **DECLARES_METHOD** -> dossiers2.custom.builders.array.extend (Runtime class dictionary)
- dossiers2.custom.builders.array - **DECLARES_METHOD** -> dossiers2.custom.builders.array.fromunicode (Runtime class dictionary)
- dossiers2.custom.builders.array - **DECLARES_METHOD** -> dossiers2.custom.builders.array.append (Runtime class dictionary)
- dossiers2.custom.builders.array - **DECLARES_METHOD** -> dossiers2.custom.builders.array.count (Runtime class dictionary)
- dossiers2.custom.builders.array - **DECLARES_METHOD** -> dossiers2.custom.builders.array.buffer_info (Runtime class dictionary)
- dossiers2.custom.builders.array - **DECLARES_METHOD** -> dossiers2.custom.builders.array.fromstring (Runtime class dictionary)
- dossiers2.custom.builders.array - **DECLARES_METHOD** -> dossiers2.custom.builders.array.insert (Runtime class dictionary)
- dossiers2.custom.builders.array - **DECLARES_METHOD** -> dossiers2.custom.builders.array.write (Runtime class dictionary)
- dossiers2.custom.builders.array - **DECLARES_METHOD** -> dossiers2.custom.builders.array.tolist (Runtime class dictionary)
- dossiers2.custom.builders.array - **DECLARES_METHOD** -> dossiers2.custom.builders.array.byteswap (Runtime class dictionary)
- dossiers2.custom.builders.array - **DECLARES_METHOD** -> dossiers2.custom.builders.array.fromfile (Runtime class dictionary)
- dossiers2.custom.builders.DossierBlockDescrInterface - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dossiers2.custom.builders.DossierBlockDescrInterface - **DECLARES_METHOD** -> dossiers2.custom.builders.DossierBlockDescrInterface.updateDossierCompDescr (Runtime class dictionary)
- dossiers2.custom.builders.DossierBlockDescrInterface - **DECLARES_METHOD** -> dossiers2.custom.builders.DossierBlockDescrInterface.getChanges (Runtime class dictionary)
- dossiers2.custom.builders.DossierBlockDescrInterface - **DECLARES_METHOD** -> dossiers2.custom.builders.DossierBlockDescrInterface.clear (Runtime class dictionary)
- dossiers2.custom.builders.DossierBlockDescrInterface - **DECLARES_METHOD** -> dossiers2.custom.builders.DossierBlockDescrInterface.expand (Runtime class dictionary)
- dossiers2.custom.builders - **IMPORTS** -> struct (Runtime module namespace reference)
- dossiers2.custom.builders.zip - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dossiers2.custom.builders.zip - **DECLARES_METHOD** -> dossiers2.custom.builders.zip.next (Runtime class dictionary)
- dossiers2.custom.builders.SerializableBlockBuilder - **INHERITS** -> dossiers2.common.DossierBlockBuilders.IBlockBuilderWithRecordsLayout (Runtime class __bases__)
- dossiers2.custom.builders.SerializableBlockBuilder - **DECLARES_METHOD** -> dossiers2.custom.builders.SerializableBlockBuilder.build (Runtime class dictionary)
- dossiers2.custom.builders.Callable - **INHERITS** -> _abcoll.Callable (Runtime class __bases__)
- dossiers2.custom.builders.Callable - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dossiers2.custom.builders.Callable - **DECLARES_METHOD** -> dossiers2.custom.builders.Callable._gorg (Runtime class dictionary)
- dossiers2.custom.builders.xrange - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dossiers2.custom.builders - **IMPORTS** -> typing (Runtime module namespace reference)
- dossiers2.custom.builders.IBlockBuilderWithRecordsLayout - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dossiers2.custom.builders.IBlockBuilderWithRecordsLayout - **DECLARES_METHOD** -> dossiers2.custom.builders.IBlockBuilderWithRecordsLayout.build (Runtime class dictionary)
- dossiers2.custom.builders.BinarySetDossierBlockDescr - **INHERITS** -> dossiers2.common.DossierBlocks.DossierBlockDescrInterface (Runtime class __bases__)
- dossiers2.custom.builders.BinarySetDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.builders.BinarySetDossierBlockDescr.expand (Runtime class dictionary)
- dossiers2.custom.builders.BinarySetDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.builders.BinarySetDossierBlockDescr._BinarySetDossierBlockDescr__unpack (Runtime class dictionary)
- dossiers2.custom.builders.BinarySetDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.builders.BinarySetDossierBlockDescr._BinarySetDossierBlockDescr__cleanEmptyBytes (Runtime class dictionary)
- dossiers2.custom.builders.BinarySetDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.builders.BinarySetDossierBlockDescr._BinarySetDossierBlockDescr__toSet (Runtime class dictionary)
- dossiers2.custom.builders.BinarySetDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.builders.BinarySetDossierBlockDescr._BinarySetDossierBlockDescr__findSizeDiff (Runtime class dictionary)
- dossiers2.custom.builders.BinarySetDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.builders.BinarySetDossierBlockDescr.clear (Runtime class dictionary)
- dossiers2.custom.builders.BinarySetDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.builders.BinarySetDossierBlockDescr.remove (Runtime class dictionary)
- dossiers2.custom.builders.BinarySetDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.builders.BinarySetDossierBlockDescr.add (Runtime class dictionary)
- dossiers2.custom.builders.BinarySetDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.builders.BinarySetDossierBlockDescr.updateDossierCompDescr (Runtime class dictionary)
- dossiers2.custom.builders.BinarySetDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.builders.BinarySetDossierBlockDescr.getChanges (Runtime class dictionary)
- dossiers2.custom.builders.ComponentBinSerializer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dossiers2.custom.builders.ComponentBinSerializer - **DECLARES_METHOD** -> dossiers2.custom.builders.ComponentBinSerializer.serialize (Runtime class dictionary)
- dossiers2.custom.builders.ComponentBinSerializer - **DECLARES_METHOD** -> dossiers2.custom.builders.ComponentBinSerializer._ComponentBinSerializer__serializeString (Runtime class dictionary)
- dossiers2.custom.builders.ComponentBinSerializer - **DECLARES_METHOD** -> dossiers2.custom.builders.ComponentBinSerializer._ComponentBinSerializer__serializeCustomType (Runtime class dictionary)
- dossiers2.custom.builders.ComponentBinSerializer - **DECLARES_METHOD** -> dossiers2.custom.builders.ComponentBinSerializer._ComponentBinSerializer__serializeArray (Runtime class dictionary)
- dossiers2.custom.builders.ComponentBinSerializer - **DECLARES_METHOD** -> dossiers2.custom.builders.ComponentBinSerializer._ComponentBinSerializer__serialize (Runtime class dictionary)
- dossiers2.custom.builders - **EXPOSES_RUNTIME_INSTANCE** -> dossiers2.custom.updaters.ClanDossierVersionUpdater (Instance found in module global namespace)
- dossiers2.custom.builders - **EXPOSES_RUNTIME_INSTANCE** -> dossiers2.custom.updaters.AccountDossierVersionUpdater (Instance found in module global namespace)
- dossiers2.custom.builders - **EXPOSES_RUNTIME_INSTANCE** -> dossiers2.custom.updaters.Rated7x7DossierVersionUpdater (Instance found in module global namespace)
- dossiers2.custom.builders.BinarySetDossierBlockBuilder - **INHERITS** -> dossiers2.common.DossierBlockBuilders.IBlockBuilderWithRecordsLayout (Runtime class __bases__)
- dossiers2.custom.builders.BinarySetDossierBlockBuilder - **DECLARES_METHOD** -> dossiers2.custom.builders.BinarySetDossierBlockBuilder.build (Runtime class dictionary)
- dossiers2.custom.builders.BinarySetDossierBlockBuilder - **DECLARES_METHOD** -> dossiers2.custom.builders.BinarySetDossierBlockBuilder._BinarySetDossierBlockBuilder__buildValueToPosition (Runtime class dictionary)
- dossiers2.custom.builders.ListDossierBlockDescr - **INHERITS** -> dossiers2.common.DossierBlocks.DossierBlockDescrInterface (Runtime class __bases__)
- dossiers2.custom.builders.ListDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.builders.ListDossierBlockDescr.append (Runtime class dictionary)
- dossiers2.custom.builders.ListDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.builders.ListDossierBlockDescr.count (Runtime class dictionary)
- dossiers2.custom.builders.ListDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.builders.ListDossierBlockDescr.extend (Runtime class dictionary)
- dossiers2.custom.builders.ListDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.builders.ListDossierBlockDescr._ListDossierBlockDescr__unpack (Runtime class dictionary)
- dossiers2.custom.builders.ListDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.builders.ListDossierBlockDescr.remove (Runtime class dictionary)
- dossiers2.custom.builders.ListDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.builders.ListDossierBlockDescr.updateDossierCompDescr (Runtime class dictionary)
- dossiers2.custom.builders.ListDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.builders.ListDossierBlockDescr.expand (Runtime class dictionary)
- dossiers2.custom.builders.ListDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.builders.ListDossierBlockDescr.clear (Runtime class dictionary)
- dossiers2.custom.builders.ListDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.builders.ListDossierBlockDescr.getChanges (Runtime class dictionary)
- dossiers2.custom.builders.DictBlockBuilder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dossiers2.custom.builders.DictBlockBuilder - **DECLARES_METHOD** -> dossiers2.custom.builders.DictBlockBuilder.build (Runtime class dictionary)
- dossiers2.custom.builders - **EXPOSES_RUNTIME_INSTANCE** -> dossiers2.custom.updaters.VehicleDossierVersionUpdater (Instance found in module global namespace)
- dossiers2.custom.builders.Dict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- dossiers2.custom.builders.Dict - **INHERITS** -> typing.MutableMapping (Runtime class __bases__)
- dossiers2.custom.builders.Dict - **DECLARES_METHOD** -> dossiers2.custom.builders.Dict._gorg (Runtime class dictionary)
- dossiers2.custom.builders.Type - **INHERITS** -> typing.Generic (Runtime class __bases__)
- dossiers2.custom.builders.Type - **DECLARES_METHOD** -> dossiers2.custom.builders.Type._gorg (Runtime class dictionary)
- dossiers2.custom.builders.SerializableComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dossiers2.custom.builders.SerializableComponent - **DECLARES_METHOD** -> dossiers2.custom.builders.SerializableComponent.weak_eq (Runtime class dictionary)
- dossiers2.custom.builders.SerializableComponent - **DECLARES_METHOD** -> dossiers2.custom.builders.SerializableComponent.to_dict (Runtime class dictionary)
- dossiers2.custom.builders.SerializableComponent - **DECLARES_METHOD** -> dossiers2.custom.builders.SerializableComponent._SerializableComponent__writeStr (Runtime class dictionary)
- dossiers2.custom.builders.SerializableComponent - **DECLARES_METHOD** -> dossiers2.custom.builders.SerializableComponent.isFilled (Runtime class dictionary)
- dossiers2.custom.builders.SerializableComponent - **DECLARES_METHOD** -> dossiers2.custom.builders.SerializableComponent.copy (Runtime class dictionary)
- dossiers2.custom.builders.SerializableComponent - **DECLARES_METHOD** -> dossiers2.custom.builders.SerializableComponent._SerializableComponent__eq (Runtime class dictionary)
- dossiers2.custom.builders.DossierVersionUpdaterBase - **INHERITS** -> VersionUpdater.VersionUpdaterBase (Runtime class __bases__)
- dossiers2.custom.builders.DossierVersionUpdaterBase - **DECLARES_METHOD** -> dossiers2.custom.builders.DossierVersionUpdaterBase.updateVersion (Runtime class dictionary)
- dossiers2.custom.builders.ListBlockBuilder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dossiers2.custom.builders.ListBlockBuilder - **DECLARES_METHOD** -> dossiers2.custom.builders.ListBlockBuilder.build (Runtime class dictionary)
- dossiers2.custom.builders.StaticDossierBlockDescr - **INHERITS** -> dossiers2.common.DossierBlocks.DossierBlockDescrInterface (Runtime class __bases__)
- dossiers2.custom.builders.StaticDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.builders.StaticDossierBlockDescr.clear (Runtime class dictionary)
- dossiers2.custom.builders.StaticDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.builders.StaticDossierBlockDescr.get (Runtime class dictionary)
- dossiers2.custom.builders.StaticDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.builders.StaticDossierBlockDescr._StaticDossierBlockDescr__getValuesForPacking (Runtime class dictionary)
- dossiers2.custom.builders.StaticDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.builders.StaticDossierBlockDescr.updateDossierCompDescr (Runtime class dictionary)
- dossiers2.custom.builders.StaticDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.builders.StaticDossierBlockDescr.expand (Runtime class dictionary)
- dossiers2.custom.builders.StaticDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.builders.StaticDossierBlockDescr.getChanges (Runtime class dictionary)
- dossiers2.custom.builders - **IMPORTS** -> dossiers2 (Runtime module namespace reference)
- dossiers2.custom.builders - **EXPOSES_RUNTIME_INSTANCE** -> dossiers2.custom.updaters.ClubDossierVersionUpdater (Instance found in module global namespace)
- dossiers2.custom.builders.DictDossierBlockDescr - **INHERITS** -> dossiers2.common.DossierBlocks.DossierBlockDescrInterface (Runtime class __bases__)
- dossiers2.custom.builders.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.builders.DictDossierBlockDescr.get (Runtime class dictionary)
- dossiers2.custom.builders.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.builders.DictDossierBlockDescr.keys (Runtime class dictionary)
- dossiers2.custom.builders.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.builders.DictDossierBlockDescr.pop (Runtime class dictionary)
- dossiers2.custom.builders.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.builders.DictDossierBlockDescr.iteritems (Runtime class dictionary)
- dossiers2.custom.builders.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.builders.DictDossierBlockDescr.iterkeys (Runtime class dictionary)
- dossiers2.custom.builders.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.builders.DictDossierBlockDescr.setdefault (Runtime class dictionary)
- dossiers2.custom.builders.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.builders.DictDossierBlockDescr.items (Runtime class dictionary)
- dossiers2.custom.builders.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.builders.DictDossierBlockDescr.clear (Runtime class dictionary)
- dossiers2.custom.builders.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.builders.DictDossierBlockDescr._DictDossierBlockDescr__unpack (Runtime class dictionary)
- dossiers2.custom.builders.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.builders.DictDossierBlockDescr.values (Runtime class dictionary)
- dossiers2.custom.builders.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.builders.DictDossierBlockDescr.expand (Runtime class dictionary)
- dossiers2.custom.builders.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.builders.DictDossierBlockDescr.itervalues (Runtime class dictionary)
- dossiers2.custom.builders.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.builders.DictDossierBlockDescr.updateDossierCompDescr (Runtime class dictionary)
- dossiers2.custom.builders.DictDossierBlockDescr - **DECLARES_METHOD** -> dossiers2.custom.builders.DictDossierBlockDescr.getChanges (Runtime class dictionary)
- dossiers2.custom.builders.List - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- dossiers2.custom.builders.List - **INHERITS** -> typing.MutableSequence (Runtime class __bases__)
- dossiers2.custom.builders.List - **DECLARES_METHOD** -> dossiers2.custom.builders.List._gorg (Runtime class dictionary)
- dossiers2.custom.builders - **IMPORTS** -> sys (Runtime module namespace reference)
- dossiers2.custom.builders.StaticSizeBlockBuilder - **INHERITS** -> dossiers2.common.DossierBlockBuilders.IBlockBuilderWithRecordsLayout (Runtime class __bases__)
- dossiers2.custom.builders.StaticSizeBlockBuilder - **DECLARES_METHOD** -> dossiers2.custom.builders.StaticSizeBlockBuilder.build (Runtime class dictionary)
- dossiers2.custom.builders.range - **INHERITS** -> _abcoll.Sequence (Runtime class __bases__)
- dossiers2.custom.builders.range - **DECLARES_METHOD** -> dossiers2.custom.builders.range.count (Runtime class dictionary)
- dossiers2.custom.builders.range - **DECLARES_METHOD** -> dossiers2.custom.builders.range.index (Runtime class dictionary)
- dossiers2.custom.builders.range - **DECLARES_PROPERTY** -> dossiers2.custom.builders.range.stop (Runtime property descriptor)
- dossiers2.custom.builders.range - **DECLARES_PROPERTY** -> dossiers2.custom.builders.range.start (Runtime property descriptor)
- dossiers2.custom.builders.range - **DECLARES_PROPERTY** -> dossiers2.custom.builders.range.step (Runtime property descriptor)
- dossiers2.custom.builders.range - **DECLARES_METHOD** -> dossiers2.custom.builders.range._newrange__getitem_slice (Runtime class dictionary)
- dossiers2.custom.builders.DossierBuilder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dossiers2.custom.builders.DossierBuilder - **DECLARES_METHOD** -> dossiers2.custom.builders.DossierBuilder.build (Runtime class dictionary)
- dossiers2.custom.builders.Tuple - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- dossiers2.custom.builders.Tuple - **DECLARES_METHOD** -> dossiers2.custom.builders.Tuple._gorg (Runtime class dictionary)
- dossiers2.custom.builders - **IMPORTS** -> weakref (Runtime module namespace reference)
- dossiers2.custom.builders.VersionUpdaterBase - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dossiers2.custom.builders.VersionUpdaterBase - **DECLARES_METHOD** -> dossiers2.custom.builders.VersionUpdaterBase._VersionUpdaterBase__buildUpdaters (Runtime class dictionary)
- dossiers2.custom.builders.VersionUpdaterBase - **DECLARES_METHOD** -> dossiers2.custom.builders.VersionUpdaterBase._updateToLatestVersion (Runtime class dictionary)
- dossiers2.custom.builders.VersionUpdaterBase - **DECLARES_PROPERTY** -> dossiers2.custom.builders.VersionUpdaterBase.latestVersion (Runtime property descriptor)
- dossiers2.custom.builders.VersionUpdaterBase - **DECLARES_METHOD** -> dossiers2.custom.builders.VersionUpdaterBase._VersionUpdaterBase__getUpdaters (Runtime class dictionary)
- dossiers2.custom.builders.Iterable - **INHERITS** -> _abcoll.Iterable (Runtime class __bases__)
- dossiers2.custom.builders.Iterable - **INHERITS** -> typing.Generic (Runtime class __bases__)
- dossiers2.custom.builders.Iterable - **DECLARES_METHOD** -> dossiers2.custom.builders.Iterable._gorg (Runtime class dictionary)
- dossiers2.custom.builders - **IMPORTS** -> time (Runtime module namespace reference)