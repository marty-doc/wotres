# dossiers2.custom.updaters

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/dossiers2.custom.updaters
- **Objects:** 59
- **Updated:** 2026-12-02 10:58:54

## Objects

### dossiers2.custom.updaters

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/dossiers2/custom/updaters.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 285, 
  "attribute_names": [
    "ACCOUNT_DOSSIER_UPDATE_FUNCTION_TEMPLATE", 
    "ACCOUNT_DOSSIER_VERSION", 
    "AccountDossierVersionUpdater", 
    "CLAN_DOSSIER_UPDATE_FUNCTION_TEMPLATE", 
    "CLAN_DOSSIER_VERSION", 
    "CLUB_DOSSIER_UPDATE_FUNCTION_TEMPLATE", 
    "CLUB_DOSSIER_VERSION", 
    "ClanDossierVersionUpdater", 
    "ClubDossierVersionUpdater", 
    "DossierVersionUpdaterBase", 
    "LOG_DEBUG_DEV", 
    "RATED7X7_DOSSIER_UPDATE_FUNCTION_TEMPLATE", 
    "RATED7X7_DOSSIER_VERSION", 
    "RECORD_CONFIGS", 
    "Rated7x7DossierVersionUpdater", 
    "TANKMAN_DOSSIER_UPDATE_FUNCTION_TEMPLATE", 
    "TANKMAN_DOSSIER_VERSION", 
    "TankmanDossierVersionUpdater", 
    "VEHICLE_DOSSIER_MINIMAL_SUPPORTED_VERSION", 
    "VEHICLE_DOSSIER_UPDATE_FUNCTION_TEMPLATE", 
    "VEHICLE_DOSSIER_VERSION", 
    "VehicleDossierVersionUpdater", 
    "VersionUpdaterBase", 
    "_count7x7awards", 
    "_countBattleHeroesBasedOn7x7Medals", 
    "_medalKayClass", 
    "_rankedAchievmentClass", 
    "absolute_import", 
    "addBlock", 
    "addRecords", 
    "addSeasonRecord", 
    "archiveCutSeasons", 
    "archiveMaxSeasons", 
    "archiveSeasons", 
    "division", 
    "dossiers2", 
    "getBinarySetValue", 
    "getBlockCompDescr", 
    "getBlockSize", 
    "getDictBlockRecordValues", 
    "getHeader", 
    "getNewBinarySetBlockValues", 
    "getNewStaticSizeBlockValues", 
    "getStaticSizeBlockRecordValues", 
    "partial", 
    "removeBlock", 
    "removeRecords", 
    "setBlockCompDescr", 
    "setStaticSizeBlockRecordValues", 
    "setVersion", 
    "singleton", 
    "struct", 
    "sys", 
    "updateBinaryBlockRecords", 
    "updateDictRecords", 
    "updateStaticSizeBlockRecords", 
    "viewitems", 
    "viewvalues", 
    "xrange"
  ]
}

### dossiers2.custom.updaters.ACCOUNT_DOSSIER_UPDATE_FUNCTION_TEMPLATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

__updateFromAccountDossier%d

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### dossiers2.custom.updaters.ACCOUNT_DOSSIER_VERSION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

172

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### dossiers2.custom.updaters.AccountDossierVersionUpdater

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

### dossiers2.custom.updaters.CLAN_DOSSIER_UPDATE_FUNCTION_TEMPLATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

__updateFromClanDossier%d

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Clans and Team Play

### dossiers2.custom.updaters.CLAN_DOSSIER_VERSION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Clans and Team Play

### dossiers2.custom.updaters.CLUB_DOSSIER_UPDATE_FUNCTION_TEMPLATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

__updateFromClubDossier%d

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### dossiers2.custom.updaters.CLUB_DOSSIER_VERSION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### dossiers2.custom.updaters.ClanDossierVersionUpdater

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

### dossiers2.custom.updaters.ClubDossierVersionUpdater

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

### dossiers2.custom.updaters.DossierVersionUpdaterBase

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

### dossiers2.custom.updaters.DossierVersionUpdaterBase.updateVersion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentVersion, compDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.updaters.DossierVersionUpdaterBase"
}

### dossiers2.custom.updaters.LOG_DEBUG_DEV

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### dossiers2.custom.updaters.RATED7X7_DOSSIER_UPDATE_FUNCTION_TEMPLATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

__updateFromRated7x7Dossier%d

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### dossiers2.custom.updaters.RATED7X7_DOSSIER_VERSION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### dossiers2.custom.updaters.Rated7x7DossierVersionUpdater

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

### dossiers2.custom.updaters.TANKMAN_DOSSIER_UPDATE_FUNCTION_TEMPLATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

__updateFromTankmanDossier%d

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Vehicles

### dossiers2.custom.updaters.TANKMAN_DOSSIER_VERSION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

66

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Vehicles

### dossiers2.custom.updaters.TankmanDossierVersionUpdater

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

### dossiers2.custom.updaters.VEHICLE_DOSSIER_MINIMAL_SUPPORTED_VERSION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

64

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Vehicles

### dossiers2.custom.updaters.VEHICLE_DOSSIER_UPDATE_FUNCTION_TEMPLATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

__updateFromVehicleDossier%d

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Vehicles

### dossiers2.custom.updaters.VEHICLE_DOSSIER_VERSION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

117

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Vehicles

### dossiers2.custom.updaters.VehicleDossierVersionUpdater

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

### dossiers2.custom.updaters.VersionUpdaterBase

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

### dossiers2.custom.updaters.VersionUpdaterBase._VersionUpdaterBase__buildUpdaters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.updaters.VersionUpdaterBase"
}

### dossiers2.custom.updaters.VersionUpdaterBase._VersionUpdaterBase__getUpdaters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, startVersion)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.updaters.VersionUpdaterBase"
}

### dossiers2.custom.updaters.VersionUpdaterBase._updateToLatestVersion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, versionOrGetter, checkerForCallback, logID, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.custom.updaters.VersionUpdaterBase"
}

### dossiers2.custom.updaters.VersionUpdaterBase.latestVersion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dossiers2.custom.updaters.VersionUpdaterBase"
}

### dossiers2.custom.updaters._count7x7awards

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ctx)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.custom.updaters._countBattleHeroesBasedOn7x7Medals

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ctx)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic

### dossiers2.custom.updaters._medalKayClass

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (battleHeroes)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.custom.updaters._rankedAchievmentClass

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (counter, achievmentName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios

### dossiers2.custom.updaters.addBlock

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.custom.updaters.addRecords

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (updateCtx, block, recordFormats, defaults)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.custom.updaters.addSeasonRecord

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (updateCtx, seasonKey, fields, values)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.custom.updaters.archiveCutSeasons

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (archiveName, seasonsNumber, ctx)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** File System and Packages

### dossiers2.custom.updaters.archiveMaxSeasons

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (archiveName, seasonsNumber, ctx, maxSeasonsPacking)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** File System and Packages

### dossiers2.custom.updaters.archiveSeasons

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (archiveName, seasonsNumber, ctx, seasonsPacking, seasonsNewPacking)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** File System and Packages

### dossiers2.custom.updaters.getBinarySetValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (updateCtx, block, byteNum, bitNum)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.custom.updaters.getBlockCompDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (updateCtx, block)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.custom.updaters.getBlockSize

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (updateCtx, block)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.custom.updaters.getDictBlockRecordValues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (updateCtx, block, keyFormat, valueFormat)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.custom.updaters.getHeader

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (updateCtx)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.custom.updaters.getNewBinarySetBlockValues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (layout, values)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.custom.updaters.getNewStaticSizeBlockValues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (layoutWithFormat, defaults)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.custom.updaters.getStaticSizeBlockRecordValues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (updateCtx, block, recordsPacking)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.custom.updaters.partial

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

### dossiers2.custom.updaters.removeBlock

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (updateCtx, block)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.custom.updaters.removeRecords

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (updateCtx, block, recordsPacking)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.custom.updaters.setBlockCompDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (updateCtx, block, blockCompDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.custom.updaters.setStaticSizeBlockRecordValues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (updateCtx, block, recordsPacking, recordsValues)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.custom.updaters.setVersion

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (updateCtx, version)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.custom.updaters.singleton

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.custom.updaters.updateBinaryBlockRecords

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (updateCtx, block, records)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.custom.updaters.updateDictRecords

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (updateCtx, block, keyFormat, valueFormat, values)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.custom.updaters.updateStaticSizeBlockRecords

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (updateCtx, block, records)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.custom.updaters.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### dossiers2.custom.updaters.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### dossiers2.custom.updaters.xrange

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

- dossiers2.custom.updaters - **EXPOSES_RUNTIME_INSTANCE** -> dossiers2.custom.updaters.TankmanDossierVersionUpdater (Instance found in module global namespace)
- dossiers2.custom.updaters.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dossiers2.custom.updaters - **IMPORTS** -> struct (Runtime module namespace reference)
- dossiers2.custom.updaters - **EXPOSES_RUNTIME_INSTANCE** -> dossiers2.custom.updaters.ClanDossierVersionUpdater (Instance found in module global namespace)
- dossiers2.custom.updaters - **IMPORTS** -> dossiers2 (Runtime module namespace reference)
- dossiers2.custom.updaters - **EXPOSES_RUNTIME_INSTANCE** -> dossiers2.custom.updaters.AccountDossierVersionUpdater (Instance found in module global namespace)
- dossiers2.custom.updaters.VersionUpdaterBase - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dossiers2.custom.updaters.VersionUpdaterBase - **DECLARES_METHOD** -> dossiers2.custom.updaters.VersionUpdaterBase._VersionUpdaterBase__buildUpdaters (Runtime class dictionary)
- dossiers2.custom.updaters.VersionUpdaterBase - **DECLARES_METHOD** -> dossiers2.custom.updaters.VersionUpdaterBase._updateToLatestVersion (Runtime class dictionary)
- dossiers2.custom.updaters.VersionUpdaterBase - **DECLARES_PROPERTY** -> dossiers2.custom.updaters.VersionUpdaterBase.latestVersion (Runtime property descriptor)
- dossiers2.custom.updaters.VersionUpdaterBase - **DECLARES_METHOD** -> dossiers2.custom.updaters.VersionUpdaterBase._VersionUpdaterBase__getUpdaters (Runtime class dictionary)
- dossiers2.custom.updaters - **EXPOSES_RUNTIME_INSTANCE** -> dossiers2.custom.updaters.Rated7x7DossierVersionUpdater (Instance found in module global namespace)
- dossiers2.custom.updaters.xrange - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dossiers2.custom.updaters - **EXPOSES_RUNTIME_INSTANCE** -> dossiers2.custom.updaters.VehicleDossierVersionUpdater (Instance found in module global namespace)
- dossiers2.custom.updaters - **EXPOSES_RUNTIME_INSTANCE** -> dossiers2.custom.updaters.ClubDossierVersionUpdater (Instance found in module global namespace)
- dossiers2.custom.updaters.DossierVersionUpdaterBase - **INHERITS** -> VersionUpdater.VersionUpdaterBase (Runtime class __bases__)
- dossiers2.custom.updaters.DossierVersionUpdaterBase - **DECLARES_METHOD** -> dossiers2.custom.updaters.DossierVersionUpdaterBase.updateVersion (Runtime class dictionary)
- dossiers2.custom.updaters - **IMPORTS** -> sys (Runtime module namespace reference)