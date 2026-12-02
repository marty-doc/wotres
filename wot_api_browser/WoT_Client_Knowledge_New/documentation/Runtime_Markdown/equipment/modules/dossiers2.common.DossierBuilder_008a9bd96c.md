# dossiers2.common.DossierBuilder

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/dossiers2.common.DossierBuilder
- **Objects:** 22
- **Updated:** 2026-12-02 10:58:52

## Objects

### dossiers2.common.DossierBuilder

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/dossiers2/common/DossierBuilder.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "Callable", 
    "DossierBuilder", 
    "DossierDescr", 
    "DossierVersionUpdaterBase", 
    "TYPE_BLOCK_BUILDER", 
    "Tuple", 
    "absolute_import", 
    "struct"
  ]
}

### dossiers2.common.DossierBuilder.Callable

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

### dossiers2.common.DossierBuilder.Callable._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBuilder.Callable"
}

**Additional Topics:** Client-Server Communication, Python API and Object Model

### dossiers2.common.DossierBuilder.DossierBuilder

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

### dossiers2.common.DossierBuilder.DossierBuilder.build

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBuilder.DossierBuilder"
}

### dossiers2.common.DossierBuilder.DossierDescr

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "addLogRecord", 
    "addPopUp", 
    "checkPlatformAchievements", 
    "expand", 
    "getChanges", 
    "isBlockInLayout", 
    "isEmpty", 
    "makeCompDescr", 
    "popLogRecords", 
    "popPopUps", 
    "removeBlock"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### dossiers2.common.DossierBuilder.DossierDescr.addLogRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, block, record, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBuilder.DossierDescr"
}

### dossiers2.common.DossierBuilder.DossierDescr.addPopUp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBuilder.DossierDescr"
}

### dossiers2.common.DossierBuilder.DossierDescr.checkPlatformAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, disabledAchievements, oldDossierDescr, revertAchievements)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBuilder.DossierDescr"
}

**Additional Topics:** Platform and System Integration, Progression and Economy

### dossiers2.common.DossierBuilder.DossierDescr.expand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBuilder.DossierDescr"
}

### dossiers2.common.DossierBuilder.DossierDescr.getChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBuilder.DossierDescr"
}

### dossiers2.common.DossierBuilder.DossierDescr.isBlockInLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, block)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBuilder.DossierDescr"
}

### dossiers2.common.DossierBuilder.DossierDescr.isEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBuilder.DossierDescr"
}

### dossiers2.common.DossierBuilder.DossierDescr.makeCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBuilder.DossierDescr"
}

### dossiers2.common.DossierBuilder.DossierDescr.popLogRecords

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBuilder.DossierDescr"
}

### dossiers2.common.DossierBuilder.DossierDescr.popPopUps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBuilder.DossierDescr"
}

### dossiers2.common.DossierBuilder.DossierDescr.removeBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBuilder.DossierDescr"
}

### dossiers2.common.DossierBuilder.DossierVersionUpdaterBase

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

### dossiers2.common.DossierBuilder.DossierVersionUpdaterBase.updateVersion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentVersion, compDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBuilder.DossierVersionUpdaterBase"
}

### dossiers2.common.DossierBuilder.TYPE_BLOCK_BUILDER

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### dossiers2.common.DossierBuilder.Tuple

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

### dossiers2.common.DossierBuilder.Tuple._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "dossiers2.common.DossierBuilder.Tuple"
}

## Relationships

- dossiers2.common.DossierBuilder - **IMPORTS** -> struct (Runtime module namespace reference)
- dossiers2.common.DossierBuilder.DossierBuilder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dossiers2.common.DossierBuilder.DossierBuilder - **DECLARES_METHOD** -> dossiers2.common.DossierBuilder.DossierBuilder.build (Runtime class dictionary)
- dossiers2.common.DossierBuilder.Tuple - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- dossiers2.common.DossierBuilder.Tuple - **DECLARES_METHOD** -> dossiers2.common.DossierBuilder.Tuple._gorg (Runtime class dictionary)
- dossiers2.common.DossierBuilder.Callable - **INHERITS** -> _abcoll.Callable (Runtime class __bases__)
- dossiers2.common.DossierBuilder.Callable - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dossiers2.common.DossierBuilder.Callable - **DECLARES_METHOD** -> dossiers2.common.DossierBuilder.Callable._gorg (Runtime class dictionary)
- dossiers2.common.DossierBuilder.DossierVersionUpdaterBase - **INHERITS** -> VersionUpdater.VersionUpdaterBase (Runtime class __bases__)
- dossiers2.common.DossierBuilder.DossierVersionUpdaterBase - **DECLARES_METHOD** -> dossiers2.common.DossierBuilder.DossierVersionUpdaterBase.updateVersion (Runtime class dictionary)
- dossiers2.common.DossierBuilder.DossierDescr - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- dossiers2.common.DossierBuilder.DossierDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBuilder.DossierDescr.addPopUp (Runtime class dictionary)
- dossiers2.common.DossierBuilder.DossierDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBuilder.DossierDescr.checkPlatformAchievements (Runtime class dictionary)
- dossiers2.common.DossierBuilder.DossierDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBuilder.DossierDescr.removeBlock (Runtime class dictionary)
- dossiers2.common.DossierBuilder.DossierDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBuilder.DossierDescr.makeCompDescr (Runtime class dictionary)
- dossiers2.common.DossierBuilder.DossierDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBuilder.DossierDescr.popLogRecords (Runtime class dictionary)
- dossiers2.common.DossierBuilder.DossierDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBuilder.DossierDescr.isBlockInLayout (Runtime class dictionary)
- dossiers2.common.DossierBuilder.DossierDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBuilder.DossierDescr.isEmpty (Runtime class dictionary)
- dossiers2.common.DossierBuilder.DossierDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBuilder.DossierDescr.addLogRecord (Runtime class dictionary)
- dossiers2.common.DossierBuilder.DossierDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBuilder.DossierDescr.popPopUps (Runtime class dictionary)
- dossiers2.common.DossierBuilder.DossierDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBuilder.DossierDescr.expand (Runtime class dictionary)
- dossiers2.common.DossierBuilder.DossierDescr - **DECLARES_METHOD** -> dossiers2.common.DossierBuilder.DossierDescr.getChanges (Runtime class dictionary)