# account_helpers.CustomFilesCache

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/account_helpers.CustomFilesCache
- **Objects:** 57
- **Updated:** 2026-12-02 10:57:13

## Objects

### account_helpers.CustomFilesCache

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/account_helpers/CustomFilesCache.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 51, 
  "attribute_names": [
    "BigWorld", 
    "CFC_OP_TYPE", 
    "CustomFilesCache", 
    "HIGHEST_PICKLE_PROTOCOL", 
    "INFINITE_QUEUE_SIZE", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_DEBUG", 
    "LOG_DEBUG_DEV", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "NotModifiedHandler", 
    "SoftException", 
    "ThreadPool", 
    "UnpicklingError", 
    "WorkerThread", 
    "_CACHE_VERSION", 
    "_CLIENT_VERSION", 
    "_DEFAULT_REQUEST_TIMEOUT", 
    "_LIFE_TIME_IN_MEMORY", 
    "_LOG_EXECUTING_TIME", 
    "_MAX_LIFE_TIME", 
    "_MIN_LIFE_TIME", 
    "_getClientVersion", 
    "absolute_import", 
    "base64compat", 
    "binascii", 
    "error", 
    "getFullClientVersion", 
    "getSafeDstUTCTime", 
    "isPlayerAccount", 
    "listitems", 
    "makeHttpTime", 
    "os", 
    "parseHttpTime", 
    "partial", 
    "provider", 
    "queue", 
    "random", 
    "request", 
    "response", 
    "safeCancelCallback", 
    "threading", 
    "time", 
    "unicode_from_utf8", 
    "viewitems"
  ]
}

### account_helpers.CustomFilesCache.CFC_OP_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "CHECK", 
    "DOWNLOAD", 
    "READ", 
    "WRITE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.CustomFilesCache.CustomFilesCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_CustomFilesCache__checkFile", 
    "_CustomFilesCache__get", 
    "_CustomFilesCache__idle", 
    "_CustomFilesCache__onCheckFile", 
    "_CustomFilesCache__onPostTask", 
    "_CustomFilesCache__onReadLocalFile", 
    "_CustomFilesCache__onReadRemoteFile", 
    "_CustomFilesCache__onWriteCache", 
    "_CustomFilesCache__postTask", 
    "_CustomFilesCache__prepareCache", 
    "_CustomFilesCache__readLocalFile", 
    "_CustomFilesCache__readRemoteFile", 
    "_CustomFilesCache__startTimer", 
    "_CustomFilesCache__writeCache", 
    "close", 
    "get"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.CustomFilesCache.CustomFilesCache._CustomFilesCache__checkFile

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.CustomFilesCache.CustomFilesCache"
}

### account_helpers.CustomFilesCache.CustomFilesCache._CustomFilesCache__get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.CustomFilesCache.CustomFilesCache"
}

### account_helpers.CustomFilesCache.CustomFilesCache._CustomFilesCache__idle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.CustomFilesCache.CustomFilesCache"
}

### account_helpers.CustomFilesCache.CustomFilesCache._CustomFilesCache__onCheckFile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url, showImmediately, headers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.CustomFilesCache.CustomFilesCache"
}

### account_helpers.CustomFilesCache.CustomFilesCache._CustomFilesCache__onPostTask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url, invokeAndReleaseCallbacks, remote_file)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.CustomFilesCache.CustomFilesCache"
}

### account_helpers.CustomFilesCache.CustomFilesCache._CustomFilesCache__onReadLocalFile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url, showImmediately)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.CustomFilesCache.CustomFilesCache"
}

### account_helpers.CustomFilesCache.CustomFilesCache._CustomFilesCache__onReadRemoteFile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url, showImmediately, modified_time, headers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.CustomFilesCache.CustomFilesCache"
}

**Additional Topics:** Client-Server Communication

### account_helpers.CustomFilesCache.CustomFilesCache._CustomFilesCache__onWriteCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, packet)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.CustomFilesCache.CustomFilesCache"
}

### account_helpers.CustomFilesCache.CustomFilesCache._CustomFilesCache__postTask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url, remote_file, invokeAndReleaseCallbacks)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.CustomFilesCache.CustomFilesCache"
}

### account_helpers.CustomFilesCache.CustomFilesCache._CustomFilesCache__prepareCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.CustomFilesCache.CustomFilesCache"
}

### account_helpers.CustomFilesCache.CustomFilesCache._CustomFilesCache__readLocalFile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url, showImmediately)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.CustomFilesCache.CustomFilesCache"
}

### account_helpers.CustomFilesCache.CustomFilesCache._CustomFilesCache__readRemoteFile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url, modified_time, showImmediately, headers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.CustomFilesCache.CustomFilesCache"
}

**Additional Topics:** Client-Server Communication

### account_helpers.CustomFilesCache.CustomFilesCache._CustomFilesCache__startTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.CustomFilesCache.CustomFilesCache"
}

**Additional Topics:** Timers and Scheduling

### account_helpers.CustomFilesCache.CustomFilesCache._CustomFilesCache__writeCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, packet)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.CustomFilesCache.CustomFilesCache"
}

### account_helpers.CustomFilesCache.CustomFilesCache.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.CustomFilesCache.CustomFilesCache"
}

### account_helpers.CustomFilesCache.CustomFilesCache.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.CustomFilesCache.CustomFilesCache"
}

### account_helpers.CustomFilesCache.HIGHEST_PICKLE_PROTOCOL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Networking and Protocols

### account_helpers.CustomFilesCache.INFINITE_QUEUE_SIZE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Matchmaker and Matchmaking

### account_helpers.CustomFilesCache.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### account_helpers.CustomFilesCache.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### account_helpers.CustomFilesCache.LOG_DEBUG_DEV

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### account_helpers.CustomFilesCache.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### account_helpers.CustomFilesCache.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### account_helpers.CustomFilesCache.NotModifiedHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "http_error_304"
  ], 
  "bases": [
    "urllib2.BaseHandler"
  ]
}

**Additional Topics:** Events and Handlers

### account_helpers.CustomFilesCache.NotModifiedHandler.http_error_304

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, req, fp, code, message, headers)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.CustomFilesCache.NotModifiedHandler"
}

**Additional Topics:** Events and Handlers

### account_helpers.CustomFilesCache.SoftException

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

### account_helpers.CustomFilesCache.ThreadPool

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "add_task", 
    "close", 
    "start"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.CustomFilesCache.ThreadPool.add_task

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, task)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.CustomFilesCache.ThreadPool"
}

### account_helpers.CustomFilesCache.ThreadPool.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.CustomFilesCache.ThreadPool"
}

### account_helpers.CustomFilesCache.ThreadPool.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.CustomFilesCache.ThreadPool"
}

### account_helpers.CustomFilesCache.UnpicklingError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "pickle.PickleError"
  ]
}

### account_helpers.CustomFilesCache.WorkerThread

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_WorkerThread__run", 
    "add_task", 
    "close", 
    "run"
  ], 
  "bases": [
    "threading.Thread"
  ]
}

### account_helpers.CustomFilesCache.WorkerThread._WorkerThread__run

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, **_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.CustomFilesCache.WorkerThread"
}

### account_helpers.CustomFilesCache.WorkerThread.add_task

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, task)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.CustomFilesCache.WorkerThread"
}

### account_helpers.CustomFilesCache.WorkerThread.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.CustomFilesCache.WorkerThread"
}

### account_helpers.CustomFilesCache.WorkerThread.run

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.CustomFilesCache.WorkerThread"
}

### account_helpers.CustomFilesCache._CACHE_VERSION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### account_helpers.CustomFilesCache._CLIENT_VERSION

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

**Additional Topics:** Client-Server Communication

### account_helpers.CustomFilesCache._DEFAULT_REQUEST_TIMEOUT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Timers and Scheduling

### account_helpers.CustomFilesCache._LIFE_TIME_IN_MEMORY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1200

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### account_helpers.CustomFilesCache._LOG_EXECUTING_TIME

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### account_helpers.CustomFilesCache._MAX_LIFE_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

86400

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### account_helpers.CustomFilesCache._MIN_LIFE_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

900

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### account_helpers.CustomFilesCache._getClientVersion

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication

### account_helpers.CustomFilesCache.getFullClientVersion

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication

### account_helpers.CustomFilesCache.getSafeDstUTCTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### account_helpers.CustomFilesCache.isPlayerAccount

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### account_helpers.CustomFilesCache.listitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### account_helpers.CustomFilesCache.makeHttpTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dt)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### account_helpers.CustomFilesCache.parseHttpTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### account_helpers.CustomFilesCache.partial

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

### account_helpers.CustomFilesCache.safeCancelCallback

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (callbackID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### account_helpers.CustomFilesCache.unicode_from_utf8

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text

### account_helpers.CustomFilesCache.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- account_helpers.CustomFilesCache.UnpicklingError - **INHERITS** -> pickle.PickleError (Runtime class __bases__)
- account_helpers.CustomFilesCache.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.CustomFilesCache - **IMPORTS** -> binascii (Runtime module namespace reference)
- account_helpers.CustomFilesCache - **IMPORTS** -> random (Runtime module namespace reference)
- account_helpers.CustomFilesCache.WorkerThread - **INHERITS** -> threading.Thread (Runtime class __bases__)
- account_helpers.CustomFilesCache.WorkerThread - **DECLARES_METHOD** -> account_helpers.CustomFilesCache.WorkerThread.add_task (Runtime class dictionary)
- account_helpers.CustomFilesCache.WorkerThread - **DECLARES_METHOD** -> account_helpers.CustomFilesCache.WorkerThread.run (Runtime class dictionary)
- account_helpers.CustomFilesCache.WorkerThread - **DECLARES_METHOD** -> account_helpers.CustomFilesCache.WorkerThread._WorkerThread__run (Runtime class dictionary)
- account_helpers.CustomFilesCache.WorkerThread - **DECLARES_METHOD** -> account_helpers.CustomFilesCache.WorkerThread.close (Runtime class dictionary)
- account_helpers.CustomFilesCache.CustomFilesCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.CustomFilesCache.CustomFilesCache - **DECLARES_METHOD** -> account_helpers.CustomFilesCache.CustomFilesCache._CustomFilesCache__postTask (Runtime class dictionary)
- account_helpers.CustomFilesCache.CustomFilesCache - **DECLARES_METHOD** -> account_helpers.CustomFilesCache.CustomFilesCache._CustomFilesCache__writeCache (Runtime class dictionary)
- account_helpers.CustomFilesCache.CustomFilesCache - **DECLARES_METHOD** -> account_helpers.CustomFilesCache.CustomFilesCache.get (Runtime class dictionary)
- account_helpers.CustomFilesCache.CustomFilesCache - **DECLARES_METHOD** -> account_helpers.CustomFilesCache.CustomFilesCache._CustomFilesCache__idle (Runtime class dictionary)
- account_helpers.CustomFilesCache.CustomFilesCache - **DECLARES_METHOD** -> account_helpers.CustomFilesCache.CustomFilesCache.close (Runtime class dictionary)
- account_helpers.CustomFilesCache.CustomFilesCache - **DECLARES_METHOD** -> account_helpers.CustomFilesCache.CustomFilesCache._CustomFilesCache__onReadRemoteFile (Runtime class dictionary)
- account_helpers.CustomFilesCache.CustomFilesCache - **DECLARES_METHOD** -> account_helpers.CustomFilesCache.CustomFilesCache._CustomFilesCache__startTimer (Runtime class dictionary)
- account_helpers.CustomFilesCache.CustomFilesCache - **DECLARES_METHOD** -> account_helpers.CustomFilesCache.CustomFilesCache._CustomFilesCache__checkFile (Runtime class dictionary)
- account_helpers.CustomFilesCache.CustomFilesCache - **DECLARES_METHOD** -> account_helpers.CustomFilesCache.CustomFilesCache._CustomFilesCache__readRemoteFile (Runtime class dictionary)
- account_helpers.CustomFilesCache.CustomFilesCache - **DECLARES_METHOD** -> account_helpers.CustomFilesCache.CustomFilesCache._CustomFilesCache__prepareCache (Runtime class dictionary)
- account_helpers.CustomFilesCache.CustomFilesCache - **DECLARES_METHOD** -> account_helpers.CustomFilesCache.CustomFilesCache._CustomFilesCache__onWriteCache (Runtime class dictionary)
- account_helpers.CustomFilesCache.CustomFilesCache - **DECLARES_METHOD** -> account_helpers.CustomFilesCache.CustomFilesCache._CustomFilesCache__onCheckFile (Runtime class dictionary)
- account_helpers.CustomFilesCache.CustomFilesCache - **DECLARES_METHOD** -> account_helpers.CustomFilesCache.CustomFilesCache._CustomFilesCache__readLocalFile (Runtime class dictionary)
- account_helpers.CustomFilesCache.CustomFilesCache - **DECLARES_METHOD** -> account_helpers.CustomFilesCache.CustomFilesCache._CustomFilesCache__onPostTask (Runtime class dictionary)
- account_helpers.CustomFilesCache.CustomFilesCache - **DECLARES_METHOD** -> account_helpers.CustomFilesCache.CustomFilesCache._CustomFilesCache__get (Runtime class dictionary)
- account_helpers.CustomFilesCache.CustomFilesCache - **DECLARES_METHOD** -> account_helpers.CustomFilesCache.CustomFilesCache._CustomFilesCache__onReadLocalFile (Runtime class dictionary)
- account_helpers.CustomFilesCache - **IMPORTS** -> future.moves.urllib.response (Runtime module namespace reference)
- account_helpers.CustomFilesCache.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- account_helpers.CustomFilesCache.ThreadPool - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.CustomFilesCache.ThreadPool - **DECLARES_METHOD** -> account_helpers.CustomFilesCache.ThreadPool.start (Runtime class dictionary)
- account_helpers.CustomFilesCache.ThreadPool - **DECLARES_METHOD** -> account_helpers.CustomFilesCache.ThreadPool.add_task (Runtime class dictionary)
- account_helpers.CustomFilesCache.ThreadPool - **DECLARES_METHOD** -> account_helpers.CustomFilesCache.ThreadPool.close (Runtime class dictionary)
- account_helpers.CustomFilesCache - **IMPORTS** -> py2to3.compat.base64compat (Runtime module namespace reference)
- account_helpers.CustomFilesCache - **IMPORTS** -> future.moves.urllib.request (Runtime module namespace reference)
- account_helpers.CustomFilesCache - **IMPORTS** -> shelve (Runtime module namespace reference)
- account_helpers.CustomFilesCache.CFC_OP_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.CustomFilesCache - **IMPORTS** -> future.moves.queue (Runtime module namespace reference)
- account_helpers.CustomFilesCache - **IMPORTS** -> threading (Runtime module namespace reference)
- account_helpers.CustomFilesCache - **IMPORTS** -> future.moves.urllib.error (Runtime module namespace reference)
- account_helpers.CustomFilesCache - **IMPORTS** -> time (Runtime module namespace reference)
- account_helpers.CustomFilesCache.NotModifiedHandler - **INHERITS** -> urllib2.BaseHandler (Runtime class __bases__)
- account_helpers.CustomFilesCache.NotModifiedHandler - **DECLARES_METHOD** -> account_helpers.CustomFilesCache.NotModifiedHandler.http_error_304 (Runtime class dictionary)
- account_helpers.CustomFilesCache - **IMPORTS** -> os (Runtime module namespace reference)
- account_helpers.CustomFilesCache - **IMPORTS** -> BigWorld (Runtime module namespace reference)