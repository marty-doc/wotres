# persistent_data_cache

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/persistent_data_cache
- **Objects:** 44
- **Updated:** 2026-12-02 11:22:25

## Objects

### persistent_data_cache

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/persistent_data_cache/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "BasePDCConfig", 
    "BigWorld", 
    "ClientForceCreatingPDCManager", 
    "DefaultPDCEventsDispatcher", 
    "DefaultPDCManager", 
    "DefaultPDCache", 
    "ExitCode", 
    "PDC_CACHE_FILE_PATH", 
    "PDC_CREATE_ARG", 
    "PDC_OFF_ARG", 
    "ThreadSavingPDCache", 
    "_eventDispatcher", 
    "_logger", 
    "absolute_import", 
    "caches", 
    "commonFini", 
    "commonInit", 
    "configs", 
    "constants", 
    "fault_tolerance", 
    "fini", 
    "getClientPDCVersion", 
    "getEventsDispatcher", 
    "getForceCreatingParam", 
    "getLogger", 
    "hasPDCOffParam", 
    "init", 
    "load", 
    "manager", 
    "save", 
    "start", 
    "sys", 
    "typing", 
    "version"
  ]
}

### persistent_data_cache.BasePDCConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "cacheFilePath", 
    "version"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration

### persistent_data_cache.ClientForceCreatingPDCManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_start"
  ], 
  "bases": [
    "persistent_data_cache_common.manager.ForceCreatingPDCManager"
  ]
}

**Additional Topics:** Client-Server Communication

### persistent_data_cache.ClientForceCreatingPDCManager._start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache.ClientForceCreatingPDCManager"
}

**Additional Topics:** Client-Server Communication

### persistent_data_cache.DefaultPDCEventsDispatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_manager", 
    "fini", 
    "onCacheDataSavingStarted", 
    "onCachedDataLoaded", 
    "onCachedDataSaved", 
    "onDataDeserialized", 
    "onFailedToLoadCachedData", 
    "onFailedToSaveCachedData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers

### persistent_data_cache.DefaultPDCEventsDispatcher.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache.DefaultPDCEventsDispatcher"
}

**Additional Topics:** Events and Handlers

### persistent_data_cache.DefaultPDCManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_cache", 
    "_dataCreateTiming", 
    "_dataProviders", 
    "_loadData", 
    "_logger", 
    "_register", 
    "_start", 
    "_started", 
    "fini", 
    "load", 
    "save", 
    "start"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### persistent_data_cache.DefaultPDCManager._loadData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataProvider)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache.DefaultPDCManager"
}

### persistent_data_cache.DefaultPDCManager._register

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, factory, serializer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache.DefaultPDCManager"
}

### persistent_data_cache.DefaultPDCManager._start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache.DefaultPDCManager"
}

### persistent_data_cache.DefaultPDCManager.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache.DefaultPDCManager"
}

### persistent_data_cache.DefaultPDCManager.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, factory, serializer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache.DefaultPDCManager"
}

### persistent_data_cache.DefaultPDCManager.save

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache.DefaultPDCManager"
}

### persistent_data_cache.DefaultPDCManager.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache.DefaultPDCManager"
}

### persistent_data_cache.DefaultPDCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_deleteFile", 
    "_isFileExist", 
    "_loadCachedData", 
    "_saveCachedData"
  ], 
  "bases": [
    "persistent_data_cache_common.caches.BasePDCache"
  ]
}

### persistent_data_cache.DefaultPDCache._deleteFile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filePath)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache.DefaultPDCache"
}

### persistent_data_cache.DefaultPDCache._isFileExist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filePath)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache.DefaultPDCache"
}

### persistent_data_cache.DefaultPDCache._loadCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filePath)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache.DefaultPDCache"
}

### persistent_data_cache.DefaultPDCache._saveCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filePath, cachedData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache.DefaultPDCache"
}

### persistent_data_cache.ExitCode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "FAILED", 
    "SUCCESS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### persistent_data_cache.ExitCode._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache.ExitCode"
}

**Additional Topics:** Localization and Text

### persistent_data_cache.PDC_CACHE_FILE_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

./data.wgpdc

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** File System and Packages

### persistent_data_cache.PDC_CREATE_ARG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

pdcCreate

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### persistent_data_cache.PDC_OFF_ARG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

pdcOff

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### persistent_data_cache.ThreadSavingPDCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_startJob", 
    "_threadWorker", 
    "_tryToDeleteCacheFile", 
    "_tryToSaveCachedData", 
    "_tryToSerializeData", 
    "destroy", 
    "save"
  ], 
  "bases": [
    "persistent_data_cache_common.caches.DefaultPDCache"
  ]
}

### persistent_data_cache.ThreadSavingPDCache._startJob

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache.ThreadSavingPDCache"
}

### persistent_data_cache.ThreadSavingPDCache._tryToDeleteCacheFile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache.ThreadSavingPDCache"
}

### persistent_data_cache.ThreadSavingPDCache._tryToSaveCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache.ThreadSavingPDCache"
}

### persistent_data_cache.ThreadSavingPDCache._tryToSerializeData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache.ThreadSavingPDCache"
}

### persistent_data_cache.ThreadSavingPDCache.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache.ThreadSavingPDCache"
}

**Additional Topics:** Damage and Destruction

### persistent_data_cache.ThreadSavingPDCache.save

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache.ThreadSavingPDCache"
}

### persistent_data_cache._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Logging and Diagnostics

### persistent_data_cache.commonFini

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### persistent_data_cache.commonInit

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (mgr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### persistent_data_cache.fini

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### persistent_data_cache.getClientPDCVersion

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication

### persistent_data_cache.getEventsDispatcher

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers

### persistent_data_cache.getForceCreatingParam

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### persistent_data_cache.getLogger

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*names)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### persistent_data_cache.hasPDCOffParam

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### persistent_data_cache.init

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (scriptsConfig, engineConfig, userPreferences, gameLoadingStep)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### persistent_data_cache.load

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### persistent_data_cache.save

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### persistent_data_cache.start

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- persistent_data_cache - **IMPORTS** -> persistent_data_cache.fault_tolerance (Runtime module namespace reference)
- persistent_data_cache.DefaultPDCache - **INHERITS** -> persistent_data_cache_common.caches.BasePDCache (Runtime class __bases__)
- persistent_data_cache.DefaultPDCache - **DECLARES_METHOD** -> persistent_data_cache.DefaultPDCache._saveCachedData (Runtime class dictionary)
- persistent_data_cache.DefaultPDCache - **DECLARES_METHOD** -> persistent_data_cache.DefaultPDCache._loadCachedData (Runtime class dictionary)
- persistent_data_cache.DefaultPDCache - **DECLARES_METHOD** -> persistent_data_cache.DefaultPDCache._deleteFile (Runtime class dictionary)
- persistent_data_cache.DefaultPDCache - **DECLARES_METHOD** -> persistent_data_cache.DefaultPDCache._isFileExist (Runtime class dictionary)
- persistent_data_cache - **IMPORTS** -> sys (Runtime module namespace reference)
- persistent_data_cache - **IMPORTS** -> persistent_data_cache.manager (Runtime module namespace reference)
- persistent_data_cache.ThreadSavingPDCache - **INHERITS** -> persistent_data_cache_common.caches.DefaultPDCache (Runtime class __bases__)
- persistent_data_cache.ThreadSavingPDCache - **DECLARES_METHOD** -> persistent_data_cache.ThreadSavingPDCache._startJob (Runtime class dictionary)
- persistent_data_cache.ThreadSavingPDCache - **DECLARES_METHOD** -> persistent_data_cache.ThreadSavingPDCache._tryToSerializeData (Runtime class dictionary)
- persistent_data_cache.ThreadSavingPDCache - **DECLARES_METHOD** -> persistent_data_cache.ThreadSavingPDCache._tryToDeleteCacheFile (Runtime class dictionary)
- persistent_data_cache.ThreadSavingPDCache - **DECLARES_METHOD** -> persistent_data_cache.ThreadSavingPDCache.destroy (Runtime class dictionary)
- persistent_data_cache.ThreadSavingPDCache - **DECLARES_METHOD** -> persistent_data_cache.ThreadSavingPDCache.save (Runtime class dictionary)
- persistent_data_cache.ThreadSavingPDCache - **DECLARES_METHOD** -> persistent_data_cache.ThreadSavingPDCache._tryToSaveCachedData (Runtime class dictionary)
- persistent_data_cache.DefaultPDCManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- persistent_data_cache.DefaultPDCManager - **DECLARES_METHOD** -> persistent_data_cache.DefaultPDCManager.load (Runtime class dictionary)
- persistent_data_cache.DefaultPDCManager - **DECLARES_METHOD** -> persistent_data_cache.DefaultPDCManager._loadData (Runtime class dictionary)
- persistent_data_cache.DefaultPDCManager - **DECLARES_METHOD** -> persistent_data_cache.DefaultPDCManager.save (Runtime class dictionary)
- persistent_data_cache.DefaultPDCManager - **DECLARES_METHOD** -> persistent_data_cache.DefaultPDCManager._register (Runtime class dictionary)
- persistent_data_cache.DefaultPDCManager - **DECLARES_METHOD** -> persistent_data_cache.DefaultPDCManager.fini (Runtime class dictionary)
- persistent_data_cache.DefaultPDCManager - **DECLARES_METHOD** -> persistent_data_cache.DefaultPDCManager.start (Runtime class dictionary)
- persistent_data_cache.DefaultPDCManager - **DECLARES_METHOD** -> persistent_data_cache.DefaultPDCManager._start (Runtime class dictionary)
- persistent_data_cache.ClientForceCreatingPDCManager - **INHERITS** -> persistent_data_cache_common.manager.ForceCreatingPDCManager (Runtime class __bases__)
- persistent_data_cache.ClientForceCreatingPDCManager - **DECLARES_METHOD** -> persistent_data_cache.ClientForceCreatingPDCManager._start (Runtime class dictionary)
- persistent_data_cache - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- persistent_data_cache - **IMPORTS** -> persistent_data_cache.configs (Runtime module namespace reference)
- persistent_data_cache.BasePDCConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- persistent_data_cache - **IMPORTS** -> constants (Runtime module namespace reference)
- persistent_data_cache.DefaultPDCEventsDispatcher - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- persistent_data_cache.DefaultPDCEventsDispatcher - **DECLARES_METHOD** -> persistent_data_cache.DefaultPDCEventsDispatcher.fini (Runtime class dictionary)
- persistent_data_cache - **IMPORTS** -> persistent_data_cache.version (Runtime module namespace reference)
- persistent_data_cache - **IMPORTS** -> typing (Runtime module namespace reference)
- persistent_data_cache.ExitCode - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- persistent_data_cache.ExitCode - **DECLARES_METHOD** -> persistent_data_cache.ExitCode._member_type_ (Runtime class dictionary)
- persistent_data_cache - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- persistent_data_cache - **IMPORTS** -> persistent_data_cache.caches (Runtime module namespace reference)