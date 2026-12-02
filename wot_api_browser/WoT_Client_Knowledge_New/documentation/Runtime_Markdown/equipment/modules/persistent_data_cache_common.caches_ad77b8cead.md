# persistent_data_cache_common.caches

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/persistent_data_cache_common.caches
- **Objects:** 38
- **Updated:** 2026-12-02 11:22:26

## Objects

### persistent_data_cache_common.caches

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/persistent_data_cache_common/caches.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "AsyncReturn", 
    "BasePDCache", 
    "BrokenPromiseError", 
    "DEFAULT_SAVING_TIMEOUT", 
    "DefaultPDCache", 
    "MeasureExecutionTime", 
    "SavingCacheCanceledException", 
    "SavingCacheFailedException", 
    "SoftException", 
    "TimeoutError", 
    "_SavingPDCStates", 
    "absolute_import", 
    "cached_data", 
    "enum", 
    "forwardAsFuture", 
    "getLogger", 
    "os", 
    "typing", 
    "wg_async", 
    "wg_await"
  ]
}

### persistent_data_cache_common.caches.AsyncReturn

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

**Additional Topics:** Client-Server Communication

### persistent_data_cache_common.caches.BasePDCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_cachedData", 
    "_config", 
    "_deleteFile", 
    "_destroyed", 
    "_events", 
    "_getCachedData", 
    "_isFileExist", 
    "_loadCachedData", 
    "_logger", 
    "_save", 
    "_saveCachedData", 
    "_savingState", 
    "_tryToDeleteCacheFile", 
    "_tryToLoadCachedData", 
    "_tryToSaveCachedData", 
    "_tryToSerializeData", 
    "destroy", 
    "load", 
    "save", 
    "unload"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### persistent_data_cache_common.caches.BasePDCache._deleteFile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filePath)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.caches.BasePDCache"
}

### persistent_data_cache_common.caches.BasePDCache._getCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.caches.BasePDCache"
}

### persistent_data_cache_common.caches.BasePDCache._isFileExist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filePath)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.caches.BasePDCache"
}

### persistent_data_cache_common.caches.BasePDCache._loadCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filePath)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.caches.BasePDCache"
}

### persistent_data_cache_common.caches.BasePDCache._save

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.caches.BasePDCache"
}

### persistent_data_cache_common.caches.BasePDCache._saveCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filePath, cachedData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.caches.BasePDCache"
}

### persistent_data_cache_common.caches.BasePDCache._tryToDeleteCacheFile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filePath)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.caches.BasePDCache"
}

### persistent_data_cache_common.caches.BasePDCache._tryToLoadCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.caches.BasePDCache"
}

### persistent_data_cache_common.caches.BasePDCache._tryToSaveCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filePath, cachedData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.caches.BasePDCache"
}

### persistent_data_cache_common.caches.BasePDCache._tryToSerializeData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataProvider)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.caches.BasePDCache"
}

### persistent_data_cache_common.caches.BasePDCache.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.caches.BasePDCache"
}

**Additional Topics:** Damage and Destruction

### persistent_data_cache_common.caches.BasePDCache.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataProvider)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.caches.BasePDCache"
}

### persistent_data_cache_common.caches.BasePDCache.save

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.caches.BasePDCache"
}

### persistent_data_cache_common.caches.BasePDCache.unload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.caches.BasePDCache"
}

### persistent_data_cache_common.caches.BrokenPromiseError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

### persistent_data_cache_common.caches.DEFAULT_SAVING_TIMEOUT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

120.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Timers and Scheduling

### persistent_data_cache_common.caches.DefaultPDCache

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

### persistent_data_cache_common.caches.DefaultPDCache._deleteFile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filePath)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.caches.DefaultPDCache"
}

### persistent_data_cache_common.caches.DefaultPDCache._isFileExist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filePath)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.caches.DefaultPDCache"
}

### persistent_data_cache_common.caches.DefaultPDCache._loadCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filePath)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.caches.DefaultPDCache"
}

### persistent_data_cache_common.caches.DefaultPDCache._saveCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filePath, cachedData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.caches.DefaultPDCache"
}

### persistent_data_cache_common.caches.MeasureExecutionTime

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_createMetricName", 
    "_logger", 
    "_metricName", 
    "_totalTime", 
    "printTotalTime", 
    "start"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### persistent_data_cache_common.caches.MeasureExecutionTime._createMetricName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.caches.MeasureExecutionTime"
}

**Additional Topics:** Statistics and Analytics

### persistent_data_cache_common.caches.MeasureExecutionTime.printTotalTime

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.caches.MeasureExecutionTime"
}

### persistent_data_cache_common.caches.MeasureExecutionTime.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache_common.caches.MeasureExecutionTime"
}

### persistent_data_cache_common.caches.SavingCacheCanceledException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

**Additional Topics:** Logging and Diagnostics

### persistent_data_cache_common.caches.SavingCacheFailedException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

**Additional Topics:** Logging and Diagnostics

### persistent_data_cache_common.caches.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** Logging and Diagnostics

### persistent_data_cache_common.caches.TimeoutError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

**Additional Topics:** Timers and Scheduling

### persistent_data_cache_common.caches._SavingPDCStates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "CANCELED", 
    "IN_PROGRESS", 
    "NOT_STARTED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### persistent_data_cache_common.caches._SavingPDCStates._member_type_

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
  "owner_class": "persistent_data_cache_common.caches._SavingPDCStates"
}

**Additional Topics:** Localization and Text

### persistent_data_cache_common.caches.forwardAsFuture

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### persistent_data_cache_common.caches.getLogger

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*names)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### persistent_data_cache_common.caches.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication

### persistent_data_cache_common.caches.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- persistent_data_cache_common.caches.MeasureExecutionTime - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- persistent_data_cache_common.caches.MeasureExecutionTime - **DECLARES_METHOD** -> persistent_data_cache_common.caches.MeasureExecutionTime.start (Runtime class dictionary)
- persistent_data_cache_common.caches.MeasureExecutionTime - **DECLARES_METHOD** -> persistent_data_cache_common.caches.MeasureExecutionTime.printTotalTime (Runtime class dictionary)
- persistent_data_cache_common.caches.MeasureExecutionTime - **DECLARES_METHOD** -> persistent_data_cache_common.caches.MeasureExecutionTime._createMetricName (Runtime class dictionary)
- persistent_data_cache_common.caches.SavingCacheFailedException - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- persistent_data_cache_common.caches.AsyncReturn - **INHERITS** -> exceptions.StopIteration (Runtime class __bases__)
- persistent_data_cache_common.caches - **IMPORTS** -> persistent_data_cache_common.cached_data (Runtime module namespace reference)
- persistent_data_cache_common.caches - **IMPORTS** -> enum (Runtime module namespace reference)
- persistent_data_cache_common.caches.SavingCacheCanceledException - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- persistent_data_cache_common.caches.DefaultPDCache - **INHERITS** -> persistent_data_cache_common.caches.BasePDCache (Runtime class __bases__)
- persistent_data_cache_common.caches.DefaultPDCache - **DECLARES_METHOD** -> persistent_data_cache_common.caches.DefaultPDCache._saveCachedData (Runtime class dictionary)
- persistent_data_cache_common.caches.DefaultPDCache - **DECLARES_METHOD** -> persistent_data_cache_common.caches.DefaultPDCache._loadCachedData (Runtime class dictionary)
- persistent_data_cache_common.caches.DefaultPDCache - **DECLARES_METHOD** -> persistent_data_cache_common.caches.DefaultPDCache._deleteFile (Runtime class dictionary)
- persistent_data_cache_common.caches.DefaultPDCache - **DECLARES_METHOD** -> persistent_data_cache_common.caches.DefaultPDCache._isFileExist (Runtime class dictionary)
- persistent_data_cache_common.caches._SavingPDCStates - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- persistent_data_cache_common.caches._SavingPDCStates - **DECLARES_METHOD** -> persistent_data_cache_common.caches._SavingPDCStates._member_type_ (Runtime class dictionary)
- persistent_data_cache_common.caches.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- persistent_data_cache_common.caches.TimeoutError - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- persistent_data_cache_common.caches.BasePDCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- persistent_data_cache_common.caches.BasePDCache - **DECLARES_METHOD** -> persistent_data_cache_common.caches.BasePDCache.load (Runtime class dictionary)
- persistent_data_cache_common.caches.BasePDCache - **DECLARES_METHOD** -> persistent_data_cache_common.caches.BasePDCache._save (Runtime class dictionary)
- persistent_data_cache_common.caches.BasePDCache - **DECLARES_METHOD** -> persistent_data_cache_common.caches.BasePDCache._isFileExist (Runtime class dictionary)
- persistent_data_cache_common.caches.BasePDCache - **DECLARES_METHOD** -> persistent_data_cache_common.caches.BasePDCache._getCachedData (Runtime class dictionary)
- persistent_data_cache_common.caches.BasePDCache - **DECLARES_METHOD** -> persistent_data_cache_common.caches.BasePDCache._tryToSerializeData (Runtime class dictionary)
- persistent_data_cache_common.caches.BasePDCache - **DECLARES_METHOD** -> persistent_data_cache_common.caches.BasePDCache.unload (Runtime class dictionary)
- persistent_data_cache_common.caches.BasePDCache - **DECLARES_METHOD** -> persistent_data_cache_common.caches.BasePDCache._tryToDeleteCacheFile (Runtime class dictionary)
- persistent_data_cache_common.caches.BasePDCache - **DECLARES_METHOD** -> persistent_data_cache_common.caches.BasePDCache._deleteFile (Runtime class dictionary)
- persistent_data_cache_common.caches.BasePDCache - **DECLARES_METHOD** -> persistent_data_cache_common.caches.BasePDCache._loadCachedData (Runtime class dictionary)
- persistent_data_cache_common.caches.BasePDCache - **DECLARES_METHOD** -> persistent_data_cache_common.caches.BasePDCache._tryToLoadCachedData (Runtime class dictionary)
- persistent_data_cache_common.caches.BasePDCache - **DECLARES_METHOD** -> persistent_data_cache_common.caches.BasePDCache._saveCachedData (Runtime class dictionary)
- persistent_data_cache_common.caches.BasePDCache - **DECLARES_METHOD** -> persistent_data_cache_common.caches.BasePDCache.destroy (Runtime class dictionary)
- persistent_data_cache_common.caches.BasePDCache - **DECLARES_METHOD** -> persistent_data_cache_common.caches.BasePDCache.save (Runtime class dictionary)
- persistent_data_cache_common.caches.BasePDCache - **DECLARES_METHOD** -> persistent_data_cache_common.caches.BasePDCache._tryToSaveCachedData (Runtime class dictionary)
- persistent_data_cache_common.caches.BrokenPromiseError - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- persistent_data_cache_common.caches - **IMPORTS** -> typing (Runtime module namespace reference)
- persistent_data_cache_common.caches - **IMPORTS** -> os (Runtime module namespace reference)