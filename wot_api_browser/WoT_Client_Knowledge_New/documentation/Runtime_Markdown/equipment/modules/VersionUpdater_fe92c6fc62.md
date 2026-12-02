# VersionUpdater

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/VersionUpdater
- **Objects:** 8
- **Updated:** 2026-12-02 10:57:11

## Objects

### VersionUpdater

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/VersionUpdater.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "LOG_DEBUG_DEV", 
    "VersionUpdaterBase", 
    "absolute_import", 
    "sys", 
    "xrange"
  ]
}

### VersionUpdater.LOG_DEBUG_DEV

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### VersionUpdater.VersionUpdaterBase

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

### VersionUpdater.VersionUpdaterBase._VersionUpdaterBase__buildUpdaters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VersionUpdater.VersionUpdaterBase"
}

### VersionUpdater.VersionUpdaterBase._VersionUpdaterBase__getUpdaters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, startVersion)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VersionUpdater.VersionUpdaterBase"
}

### VersionUpdater.VersionUpdaterBase._updateToLatestVersion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, versionOrGetter, checkerForCallback, logID, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VersionUpdater.VersionUpdaterBase"
}

### VersionUpdater.VersionUpdaterBase.latestVersion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VersionUpdater.VersionUpdaterBase"
}

### VersionUpdater.xrange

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

- VersionUpdater - **IMPORTS** -> sys (Runtime module namespace reference)
- VersionUpdater.VersionUpdaterBase - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- VersionUpdater.VersionUpdaterBase - **DECLARES_METHOD** -> VersionUpdater.VersionUpdaterBase._VersionUpdaterBase__buildUpdaters (Runtime class dictionary)
- VersionUpdater.VersionUpdaterBase - **DECLARES_METHOD** -> VersionUpdater.VersionUpdaterBase._updateToLatestVersion (Runtime class dictionary)
- VersionUpdater.VersionUpdaterBase - **DECLARES_PROPERTY** -> VersionUpdater.VersionUpdaterBase.latestVersion (Runtime property descriptor)
- VersionUpdater.VersionUpdaterBase - **DECLARES_METHOD** -> VersionUpdater.VersionUpdaterBase._VersionUpdaterBase__getUpdaters (Runtime class dictionary)
- VersionUpdater.xrange - **INHERITS** -> __builtin__.object (Runtime class __bases__)