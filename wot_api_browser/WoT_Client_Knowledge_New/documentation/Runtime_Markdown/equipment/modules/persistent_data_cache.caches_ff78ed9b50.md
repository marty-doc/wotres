# persistent_data_cache.caches

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/persistent_data_cache.caches
- **Objects:** 28
- **Updated:** 2026-12-02 11:22:25

## Objects

### persistent_data_cache.caches

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/persistent_data_cache/caches.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "BigWorld", 
    "DEFAULT_SAVING_TIMEOUT", 
    "DefaultPDCache", 
    "Job", 
    "ThreadPool", 
    "ThreadSavingPDCache", 
    "_ThreadJob", 
    "_logger", 
    "absolute_import", 
    "getLogger", 
    "partial", 
    "typing", 
    "wg_async"
  ]
}

### persistent_data_cache.caches.DEFAULT_SAVING_TIMEOUT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

120.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Timers and Scheduling

### persistent_data_cache.caches.DefaultPDCache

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

### persistent_data_cache.caches.DefaultPDCache._deleteFile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filePath)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache.caches.DefaultPDCache"
}

### persistent_data_cache.caches.DefaultPDCache._isFileExist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filePath)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache.caches.DefaultPDCache"
}

### persistent_data_cache.caches.DefaultPDCache._loadCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filePath)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache.caches.DefaultPDCache"
}

### persistent_data_cache.caches.DefaultPDCache._saveCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filePath, cachedData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache.caches.DefaultPDCache"
}

### persistent_data_cache.caches.Job

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "doWork"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### persistent_data_cache.caches.Job.doWork

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, worker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache.caches.Job"
}

### persistent_data_cache.caches.ThreadPool

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_createNewWorker", 
    "isRunning", 
    "putJob", 
    "putLowPriorityJob", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### persistent_data_cache.caches.ThreadPool._createNewWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache.caches.ThreadPool"
}

### persistent_data_cache.caches.ThreadPool.isRunning

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "persistent_data_cache.caches.ThreadPool"
}

### persistent_data_cache.caches.ThreadPool.putJob

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, job)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache.caches.ThreadPool"
}

### persistent_data_cache.caches.ThreadPool.putLowPriorityJob

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, job)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache.caches.ThreadPool"
}

### persistent_data_cache.caches.ThreadPool.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache.caches.ThreadPool"
}

### persistent_data_cache.caches.ThreadPool.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache.caches.ThreadPool"
}

### persistent_data_cache.caches.ThreadSavingPDCache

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

### persistent_data_cache.caches.ThreadSavingPDCache._startJob

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache.caches.ThreadSavingPDCache"
}

### persistent_data_cache.caches.ThreadSavingPDCache._tryToDeleteCacheFile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache.caches.ThreadSavingPDCache"
}

### persistent_data_cache.caches.ThreadSavingPDCache._tryToSaveCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache.caches.ThreadSavingPDCache"
}

### persistent_data_cache.caches.ThreadSavingPDCache._tryToSerializeData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache.caches.ThreadSavingPDCache"
}

### persistent_data_cache.caches.ThreadSavingPDCache.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache.caches.ThreadSavingPDCache"
}

**Additional Topics:** Damage and Destruction

### persistent_data_cache.caches.ThreadSavingPDCache.save

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache.caches.ThreadSavingPDCache"
}

### persistent_data_cache.caches._ThreadJob

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "doWork"
  ], 
  "bases": [
    "helpers.threads.Job"
  ]
}

### persistent_data_cache.caches._ThreadJob.doWork

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, worker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "persistent_data_cache.caches._ThreadJob"
}

### persistent_data_cache.caches._logger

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

### persistent_data_cache.caches.getLogger

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*names)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### persistent_data_cache.caches.partial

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

## Relationships

- persistent_data_cache.caches.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- persistent_data_cache.caches - **IMPORTS** -> wg_async (Runtime module namespace reference)
- persistent_data_cache.caches.DefaultPDCache - **INHERITS** -> persistent_data_cache_common.caches.BasePDCache (Runtime class __bases__)
- persistent_data_cache.caches.DefaultPDCache - **DECLARES_METHOD** -> persistent_data_cache.caches.DefaultPDCache._saveCachedData (Runtime class dictionary)
- persistent_data_cache.caches.DefaultPDCache - **DECLARES_METHOD** -> persistent_data_cache.caches.DefaultPDCache._loadCachedData (Runtime class dictionary)
- persistent_data_cache.caches.DefaultPDCache - **DECLARES_METHOD** -> persistent_data_cache.caches.DefaultPDCache._deleteFile (Runtime class dictionary)
- persistent_data_cache.caches.DefaultPDCache - **DECLARES_METHOD** -> persistent_data_cache.caches.DefaultPDCache._isFileExist (Runtime class dictionary)
- persistent_data_cache.caches.ThreadPool - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- persistent_data_cache.caches.ThreadPool - **DECLARES_PROPERTY** -> persistent_data_cache.caches.ThreadPool.isRunning (Runtime property descriptor)
- persistent_data_cache.caches.ThreadPool - **DECLARES_METHOD** -> persistent_data_cache.caches.ThreadPool._createNewWorker (Runtime class dictionary)
- persistent_data_cache.caches.ThreadPool - **DECLARES_METHOD** -> persistent_data_cache.caches.ThreadPool.stop (Runtime class dictionary)
- persistent_data_cache.caches.ThreadPool - **DECLARES_METHOD** -> persistent_data_cache.caches.ThreadPool.start (Runtime class dictionary)
- persistent_data_cache.caches.ThreadPool - **DECLARES_METHOD** -> persistent_data_cache.caches.ThreadPool.putLowPriorityJob (Runtime class dictionary)
- persistent_data_cache.caches.ThreadPool - **DECLARES_METHOD** -> persistent_data_cache.caches.ThreadPool.putJob (Runtime class dictionary)
- persistent_data_cache.caches.Job - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- persistent_data_cache.caches.Job - **DECLARES_METHOD** -> persistent_data_cache.caches.Job.doWork (Runtime class dictionary)
- persistent_data_cache.caches.ThreadSavingPDCache - **INHERITS** -> persistent_data_cache_common.caches.DefaultPDCache (Runtime class __bases__)
- persistent_data_cache.caches.ThreadSavingPDCache - **DECLARES_METHOD** -> persistent_data_cache.caches.ThreadSavingPDCache._startJob (Runtime class dictionary)
- persistent_data_cache.caches.ThreadSavingPDCache - **DECLARES_METHOD** -> persistent_data_cache.caches.ThreadSavingPDCache._tryToSerializeData (Runtime class dictionary)
- persistent_data_cache.caches.ThreadSavingPDCache - **DECLARES_METHOD** -> persistent_data_cache.caches.ThreadSavingPDCache._tryToDeleteCacheFile (Runtime class dictionary)
- persistent_data_cache.caches.ThreadSavingPDCache - **DECLARES_METHOD** -> persistent_data_cache.caches.ThreadSavingPDCache.destroy (Runtime class dictionary)
- persistent_data_cache.caches.ThreadSavingPDCache - **DECLARES_METHOD** -> persistent_data_cache.caches.ThreadSavingPDCache.save (Runtime class dictionary)
- persistent_data_cache.caches.ThreadSavingPDCache - **DECLARES_METHOD** -> persistent_data_cache.caches.ThreadSavingPDCache._tryToSaveCachedData (Runtime class dictionary)
- persistent_data_cache.caches - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- persistent_data_cache.caches - **IMPORTS** -> typing (Runtime module namespace reference)
- persistent_data_cache.caches._ThreadJob - **INHERITS** -> helpers.threads.Job (Runtime class __bases__)
- persistent_data_cache.caches._ThreadJob - **DECLARES_METHOD** -> persistent_data_cache.caches._ThreadJob.doWork (Runtime class dictionary)
- persistent_data_cache.caches - **IMPORTS** -> BigWorld (Runtime module namespace reference)