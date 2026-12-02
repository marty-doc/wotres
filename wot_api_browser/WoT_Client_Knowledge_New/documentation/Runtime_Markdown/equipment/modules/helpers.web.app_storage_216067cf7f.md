# helpers.web.app_storage

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/helpers.web.app_storage
- **Objects:** 41
- **Updated:** 2026-12-02 11:18:22

## Objects

### helpers.web.app_storage

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/helpers/web/app_storage.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "ApplicationStorage", 
    "AsynchFileStorage", 
    "BigWorld", 
    "IStorage", 
    "LOG_CURRENT_EXCEPTION", 
    "SoftException", 
    "_CACHE_WARNING_GAP_IN_MB", 
    "_WriteFileJob", 
    "_expectDir", 
    "_logger", 
    "absolute_import", 
    "logging", 
    "os", 
    "partial", 
    "shutil", 
    "threads", 
    "unicode_from_utf8", 
    "viewvalues"
  ]
}

### helpers.web.app_storage.ApplicationStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "addApp", 
    "addAppFile", 
    "close", 
    "getApp", 
    "getAppFiles", 
    "getApps", 
    "isAppFileExist", 
    "isFileExist", 
    "load", 
    "removeApp", 
    "removeAppFile", 
    "restartWorker", 
    "rootDirPath", 
    "stopWorker", 
    "stopped"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.web.app_storage.ApplicationStorage.addApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.web.app_storage.ApplicationStorage"
}

### helpers.web.app_storage.ApplicationStorage.addAppFile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appName, key, data, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.web.app_storage.ApplicationStorage"
}

### helpers.web.app_storage.ApplicationStorage.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.web.app_storage.ApplicationStorage"
}

### helpers.web.app_storage.ApplicationStorage.getApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.web.app_storage.ApplicationStorage"
}

### helpers.web.app_storage.ApplicationStorage.getAppFiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.web.app_storage.ApplicationStorage"
}

### helpers.web.app_storage.ApplicationStorage.getApps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.web.app_storage.ApplicationStorage"
}

### helpers.web.app_storage.ApplicationStorage.isAppFileExist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appName, filename)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.web.app_storage.ApplicationStorage"
}

### helpers.web.app_storage.ApplicationStorage.isFileExist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filename)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.web.app_storage.ApplicationStorage"
}

### helpers.web.app_storage.ApplicationStorage.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.web.app_storage.ApplicationStorage"
}

### helpers.web.app_storage.ApplicationStorage.removeApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.web.app_storage.ApplicationStorage"
}

### helpers.web.app_storage.ApplicationStorage.removeAppFile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appName, filename)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.web.app_storage.ApplicationStorage"
}

### helpers.web.app_storage.ApplicationStorage.restartWorker

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.web.app_storage.ApplicationStorage"
}

### helpers.web.app_storage.ApplicationStorage.rootDirPath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.web.app_storage.ApplicationStorage"
}

**Additional Topics:** File System and Packages

### helpers.web.app_storage.ApplicationStorage.stopWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.web.app_storage.ApplicationStorage"
}

### helpers.web.app_storage.ApplicationStorage.stopped

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.web.app_storage.ApplicationStorage"
}

### helpers.web.app_storage.AsynchFileStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_AsynchFileStorage__write", 
    "add", 
    "close", 
    "getAll", 
    "isStored", 
    "remove", 
    "setWorker"
  ], 
  "bases": [
    "helpers.web.storage.IStorage"
  ]
}

**Additional Topics:** Client-Server Communication

### helpers.web.app_storage.AsynchFileStorage._AsynchFileStorage__write

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filename, data, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.web.app_storage.AsynchFileStorage"
}

**Additional Topics:** Client-Server Communication

### helpers.web.app_storage.AsynchFileStorage.add

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, data, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.web.app_storage.AsynchFileStorage"
}

**Additional Topics:** Client-Server Communication

### helpers.web.app_storage.AsynchFileStorage.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.web.app_storage.AsynchFileStorage"
}

**Additional Topics:** Client-Server Communication

### helpers.web.app_storage.AsynchFileStorage.getAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.web.app_storage.AsynchFileStorage"
}

**Additional Topics:** Client-Server Communication

### helpers.web.app_storage.AsynchFileStorage.isStored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.web.app_storage.AsynchFileStorage"
}

**Additional Topics:** Client-Server Communication, Store and Purchases

### helpers.web.app_storage.AsynchFileStorage.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.web.app_storage.AsynchFileStorage"
}

**Additional Topics:** Client-Server Communication

### helpers.web.app_storage.AsynchFileStorage.setWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, worker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.web.app_storage.AsynchFileStorage"
}

**Additional Topics:** Client-Server Communication

### helpers.web.app_storage.IStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "add", 
    "close", 
    "getAll", 
    "isStored", 
    "remove"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.web.app_storage.IStorage.add

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, data, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.web.app_storage.IStorage"
}

### helpers.web.app_storage.IStorage.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.web.app_storage.IStorage"
}

### helpers.web.app_storage.IStorage.getAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.web.app_storage.IStorage"
}

### helpers.web.app_storage.IStorage.isStored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.web.app_storage.IStorage"
}

**Additional Topics:** Store and Purchases

### helpers.web.app_storage.IStorage.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.web.app_storage.IStorage"
}

### helpers.web.app_storage.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### helpers.web.app_storage.SoftException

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

### helpers.web.app_storage._CACHE_WARNING_GAP_IN_MB

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

750

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Logging and Diagnostics

### helpers.web.app_storage._WriteFileJob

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

### helpers.web.app_storage._WriteFileJob.doWork

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, worker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.web.app_storage._WriteFileJob"
}

### helpers.web.app_storage._expectDir

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (path)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.web.app_storage._logger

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

### helpers.web.app_storage.partial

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

### helpers.web.app_storage.unicode_from_utf8

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text

### helpers.web.app_storage.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- helpers.web.app_storage.IStorage - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.web.app_storage.IStorage - **DECLARES_METHOD** -> helpers.web.app_storage.IStorage.isStored (Runtime class dictionary)
- helpers.web.app_storage.IStorage - **DECLARES_METHOD** -> helpers.web.app_storage.IStorage.close (Runtime class dictionary)
- helpers.web.app_storage.IStorage - **DECLARES_METHOD** -> helpers.web.app_storage.IStorage.getAll (Runtime class dictionary)
- helpers.web.app_storage.IStorage - **DECLARES_METHOD** -> helpers.web.app_storage.IStorage.add (Runtime class dictionary)
- helpers.web.app_storage.IStorage - **DECLARES_METHOD** -> helpers.web.app_storage.IStorage.remove (Runtime class dictionary)
- helpers.web.app_storage - **IMPORTS** -> logging (Runtime module namespace reference)
- helpers.web.app_storage.ApplicationStorage - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.web.app_storage.ApplicationStorage - **DECLARES_METHOD** -> helpers.web.app_storage.ApplicationStorage.load (Runtime class dictionary)
- helpers.web.app_storage.ApplicationStorage - **DECLARES_METHOD** -> helpers.web.app_storage.ApplicationStorage.getAppFiles (Runtime class dictionary)
- helpers.web.app_storage.ApplicationStorage - **DECLARES_METHOD** -> helpers.web.app_storage.ApplicationStorage.addAppFile (Runtime class dictionary)
- helpers.web.app_storage.ApplicationStorage - **DECLARES_METHOD** -> helpers.web.app_storage.ApplicationStorage.isAppFileExist (Runtime class dictionary)
- helpers.web.app_storage.ApplicationStorage - **DECLARES_PROPERTY** -> helpers.web.app_storage.ApplicationStorage.rootDirPath (Runtime property descriptor)
- helpers.web.app_storage.ApplicationStorage - **DECLARES_METHOD** -> helpers.web.app_storage.ApplicationStorage.close (Runtime class dictionary)
- helpers.web.app_storage.ApplicationStorage - **DECLARES_METHOD** -> helpers.web.app_storage.ApplicationStorage.isFileExist (Runtime class dictionary)
- helpers.web.app_storage.ApplicationStorage - **DECLARES_METHOD** -> helpers.web.app_storage.ApplicationStorage.addApp (Runtime class dictionary)
- helpers.web.app_storage.ApplicationStorage - **DECLARES_METHOD** -> helpers.web.app_storage.ApplicationStorage.removeApp (Runtime class dictionary)
- helpers.web.app_storage.ApplicationStorage - **DECLARES_METHOD** -> helpers.web.app_storage.ApplicationStorage.getApps (Runtime class dictionary)
- helpers.web.app_storage.ApplicationStorage - **DECLARES_METHOD** -> helpers.web.app_storage.ApplicationStorage.removeAppFile (Runtime class dictionary)
- helpers.web.app_storage.ApplicationStorage - **DECLARES_METHOD** -> helpers.web.app_storage.ApplicationStorage.getApp (Runtime class dictionary)
- helpers.web.app_storage.ApplicationStorage - **DECLARES_PROPERTY** -> helpers.web.app_storage.ApplicationStorage.stopped (Runtime property descriptor)
- helpers.web.app_storage.ApplicationStorage - **DECLARES_METHOD** -> helpers.web.app_storage.ApplicationStorage.restartWorker (Runtime class dictionary)
- helpers.web.app_storage.ApplicationStorage - **DECLARES_METHOD** -> helpers.web.app_storage.ApplicationStorage.stopWorker (Runtime class dictionary)
- helpers.web.app_storage.AsynchFileStorage - **INHERITS** -> helpers.web.storage.IStorage (Runtime class __bases__)
- helpers.web.app_storage.AsynchFileStorage - **DECLARES_METHOD** -> helpers.web.app_storage.AsynchFileStorage.setWorker (Runtime class dictionary)
- helpers.web.app_storage.AsynchFileStorage - **DECLARES_METHOD** -> helpers.web.app_storage.AsynchFileStorage.isStored (Runtime class dictionary)
- helpers.web.app_storage.AsynchFileStorage - **DECLARES_METHOD** -> helpers.web.app_storage.AsynchFileStorage.getAll (Runtime class dictionary)
- helpers.web.app_storage.AsynchFileStorage - **DECLARES_METHOD** -> helpers.web.app_storage.AsynchFileStorage.remove (Runtime class dictionary)
- helpers.web.app_storage.AsynchFileStorage - **DECLARES_METHOD** -> helpers.web.app_storage.AsynchFileStorage.add (Runtime class dictionary)
- helpers.web.app_storage.AsynchFileStorage - **DECLARES_METHOD** -> helpers.web.app_storage.AsynchFileStorage.close (Runtime class dictionary)
- helpers.web.app_storage.AsynchFileStorage - **DECLARES_METHOD** -> helpers.web.app_storage.AsynchFileStorage._AsynchFileStorage__write (Runtime class dictionary)
- helpers.web.app_storage._WriteFileJob - **INHERITS** -> helpers.threads.Job (Runtime class __bases__)
- helpers.web.app_storage._WriteFileJob - **DECLARES_METHOD** -> helpers.web.app_storage._WriteFileJob.doWork (Runtime class dictionary)
- helpers.web.app_storage - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- helpers.web.app_storage - **IMPORTS** -> helpers.threads (Runtime module namespace reference)
- helpers.web.app_storage.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- helpers.web.app_storage.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.web.app_storage - **IMPORTS** -> shutil (Runtime module namespace reference)
- helpers.web.app_storage - **IMPORTS** -> os (Runtime module namespace reference)
- helpers.web.app_storage - **IMPORTS** -> BigWorld (Runtime module namespace reference)