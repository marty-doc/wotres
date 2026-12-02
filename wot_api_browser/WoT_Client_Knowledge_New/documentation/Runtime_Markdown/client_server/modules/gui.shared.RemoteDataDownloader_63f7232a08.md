# gui.shared.RemoteDataDownloader

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/gui.shared.RemoteDataDownloader
- **Objects:** 42
- **Updated:** 2026-12-02 11:16:23

## Objects

### gui.shared.RemoteDataDownloader

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/RemoteDataDownloader.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "LIFE_TIME", 
    "LOG_DEBUG", 
    "_HttpConnectionWorker", 
    "_HttpHostDownloader", 
    "_HttpOpenPageJob", 
    "_HttpOpenUrlJob", 
    "_LocalCache", 
    "_RemoteDataDownloader", 
    "_TIMEOUT", 
    "absolute_import", 
    "base64compat", 
    "g_remoteCache", 
    "http", 
    "httplib", 
    "local_cache", 
    "map", 
    "namedtuple", 
    "partial", 
    "threading", 
    "threads", 
    "time", 
    "time_utils", 
    "viewvalues"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.shared.RemoteDataDownloader.LIFE_TIME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "MAX", 
    "MIN", 
    "isExpired"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.shared.RemoteDataDownloader.LIFE_TIME.isExpired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, expires)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.RemoteDataDownloader.LIFE_TIME"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.shared.RemoteDataDownloader.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.shared.RemoteDataDownloader._HttpConnectionWorker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "closeConnection", 
    "getConnection", 
    "terminate"
  ], 
  "bases": [
    "helpers.threads.Worker"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Networking and Protocols

### gui.shared.RemoteDataDownloader._HttpConnectionWorker.closeConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.RemoteDataDownloader._HttpConnectionWorker"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Networking and Protocols

### gui.shared.RemoteDataDownloader._HttpConnectionWorker.getConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.RemoteDataDownloader._HttpConnectionWorker"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Networking and Protocols

### gui.shared.RemoteDataDownloader._HttpConnectionWorker.terminate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.RemoteDataDownloader._HttpConnectionWorker"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Networking and Protocols

### gui.shared.RemoteDataDownloader._HttpHostDownloader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_createNewWorker"
  ], 
  "bases": [
    "helpers.threads.ThreadPool"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.shared.RemoteDataDownloader._HttpHostDownloader._createNewWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.RemoteDataDownloader._HttpHostDownloader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.shared.RemoteDataDownloader._HttpOpenPageJob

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

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.shared.RemoteDataDownloader._HttpOpenPageJob.doWork

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, worker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.RemoteDataDownloader._HttpOpenPageJob"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.shared.RemoteDataDownloader._HttpOpenUrlJob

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

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.shared.RemoteDataDownloader._HttpOpenUrlJob.doWork

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, worker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.RemoteDataDownloader._HttpOpenUrlJob"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.shared.RemoteDataDownloader._LocalCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_Record", 
    "_get", 
    "_makeKey", 
    "_put", 
    "get", 
    "has", 
    "put", 
    "update"
  ], 
  "bases": [
    "helpers.local_cache.ShelfLocalCache"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.shared.RemoteDataDownloader._LocalCache._Record

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.RemoteDataDownloader._LocalCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.shared.RemoteDataDownloader._LocalCache._get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.RemoteDataDownloader._LocalCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.shared.RemoteDataDownloader._LocalCache._makeKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.RemoteDataDownloader._LocalCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.shared.RemoteDataDownloader._LocalCache._put

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, data, lastModified, expires)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.RemoteDataDownloader._LocalCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.shared.RemoteDataDownloader._LocalCache.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.RemoteDataDownloader._LocalCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.shared.RemoteDataDownloader._LocalCache.has

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.RemoteDataDownloader._LocalCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.shared.RemoteDataDownloader._LocalCache.put

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tags, data, lastModified, expires)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.RemoteDataDownloader._LocalCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.shared.RemoteDataDownloader._LocalCache.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tags, data, lastModified, expires)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.RemoteDataDownloader._LocalCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.shared.RemoteDataDownloader._RemoteDataDownloader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_RemoteDataDownloader__cache_onRead", 
    "_RemoteDataDownloader__getFromCache", 
    "_RemoteDataDownloader__getRemoteFile", 
    "_RemoteDataDownloader__getRemoteFileByConnection", 
    "_RemoteDataDownloader__onResponseReceived", 
    "getClanEmblem32x32", 
    "getClanEmblem64x64", 
    "getClanVehicleDecal", 
    "getUrlData", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.shared.RemoteDataDownloader._RemoteDataDownloader._RemoteDataDownloader__cache_onRead

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.RemoteDataDownloader._RemoteDataDownloader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.shared.RemoteDataDownloader._RemoteDataDownloader._RemoteDataDownloader__getFromCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poolName, page)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.RemoteDataDownloader._RemoteDataDownloader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.shared.RemoteDataDownloader._RemoteDataDownloader._RemoteDataDownloader__getRemoteFile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poolName, page, callback, jobType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.RemoteDataDownloader._RemoteDataDownloader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.shared.RemoteDataDownloader._RemoteDataDownloader._RemoteDataDownloader__getRemoteFileByConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poolName, page, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.RemoteDataDownloader._RemoteDataDownloader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Networking and Protocols

### gui.shared.RemoteDataDownloader._RemoteDataDownloader._RemoteDataDownloader__onResponseReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poolName, page, callback, data, lastModified, expires)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.RemoteDataDownloader._RemoteDataDownloader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.shared.RemoteDataDownloader._RemoteDataDownloader.getClanEmblem32x32

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.RemoteDataDownloader._RemoteDataDownloader"
}

**Additional Topics:** Clans and Team Play, Crew and Skills, Equipment and Consumables, User Interface

### gui.shared.RemoteDataDownloader._RemoteDataDownloader.getClanEmblem64x64

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.RemoteDataDownloader._RemoteDataDownloader"
}

**Additional Topics:** Clans and Team Play, Crew and Skills, Equipment and Consumables, User Interface

### gui.shared.RemoteDataDownloader._RemoteDataDownloader.getClanVehicleDecal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.RemoteDataDownloader._RemoteDataDownloader"
}

**Additional Topics:** Clans and Team Play, Crew and Skills, Vehicle Customization, Equipment and Consumables

### gui.shared.RemoteDataDownloader._RemoteDataDownloader.getUrlData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.RemoteDataDownloader._RemoteDataDownloader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.shared.RemoteDataDownloader._RemoteDataDownloader.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.RemoteDataDownloader._RemoteDataDownloader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.shared.RemoteDataDownloader._RemoteDataDownloader.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.RemoteDataDownloader._RemoteDataDownloader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.shared.RemoteDataDownloader._TIMEOUT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.shared.RemoteDataDownloader.g_remoteCache

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "_RemoteDataDownloader__lock", 
      "type": "threading._RLock"
    }, 
    {
      "name": "_pools", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_RemoteDataDownloader__storageCache", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.shared.RemoteDataDownloader._RemoteDataDownloader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.shared.RemoteDataDownloader.map

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

imap(func, *iterables) --> imap object

Make an iterator that computes the function using arguments from
each of the iterables.  Like map() except that it returns
an iterator instead of a list and that it stops when the shortest
iterable is exhausted instead of filling in None for shorter
iterables.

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

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Maps and Environment

### gui.shared.RemoteDataDownloader.map.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.RemoteDataDownloader.map"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface, Maps and Environment

### gui.shared.RemoteDataDownloader.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.shared.RemoteDataDownloader.partial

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

**Additional Topics:** Crew and Skills, Equipment and Consumables, User Interface

### gui.shared.RemoteDataDownloader.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Crew and Skills, Equipment and Consumables

## Relationships

- gui.shared.RemoteDataDownloader.map - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.RemoteDataDownloader.map - **DECLARES_METHOD** -> gui.shared.RemoteDataDownloader.map.next (Runtime class dictionary)
- gui.shared.RemoteDataDownloader.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.RemoteDataDownloader - **EXPOSES_RUNTIME_INSTANCE** -> gui.shared.RemoteDataDownloader._RemoteDataDownloader (Instance found in module global namespace)
- gui.shared.RemoteDataDownloader - **IMPORTS** -> helpers.local_cache (Runtime module namespace reference)
- gui.shared.RemoteDataDownloader - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.shared.RemoteDataDownloader._RemoteDataDownloader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.RemoteDataDownloader._RemoteDataDownloader - **DECLARES_METHOD** -> gui.shared.RemoteDataDownloader._RemoteDataDownloader._RemoteDataDownloader__getRemoteFileByConnection (Runtime class dictionary)
- gui.shared.RemoteDataDownloader._RemoteDataDownloader - **DECLARES_METHOD** -> gui.shared.RemoteDataDownloader._RemoteDataDownloader._RemoteDataDownloader__cache_onRead (Runtime class dictionary)
- gui.shared.RemoteDataDownloader._RemoteDataDownloader - **DECLARES_METHOD** -> gui.shared.RemoteDataDownloader._RemoteDataDownloader._RemoteDataDownloader__onResponseReceived (Runtime class dictionary)
- gui.shared.RemoteDataDownloader._RemoteDataDownloader - **DECLARES_METHOD** -> gui.shared.RemoteDataDownloader._RemoteDataDownloader.stop (Runtime class dictionary)
- gui.shared.RemoteDataDownloader._RemoteDataDownloader - **DECLARES_METHOD** -> gui.shared.RemoteDataDownloader._RemoteDataDownloader.getClanEmblem32x32 (Runtime class dictionary)
- gui.shared.RemoteDataDownloader._RemoteDataDownloader - **DECLARES_METHOD** -> gui.shared.RemoteDataDownloader._RemoteDataDownloader.getUrlData (Runtime class dictionary)
- gui.shared.RemoteDataDownloader._RemoteDataDownloader - **DECLARES_METHOD** -> gui.shared.RemoteDataDownloader._RemoteDataDownloader.getClanEmblem64x64 (Runtime class dictionary)
- gui.shared.RemoteDataDownloader._RemoteDataDownloader - **DECLARES_METHOD** -> gui.shared.RemoteDataDownloader._RemoteDataDownloader.start (Runtime class dictionary)
- gui.shared.RemoteDataDownloader._RemoteDataDownloader - **DECLARES_METHOD** -> gui.shared.RemoteDataDownloader._RemoteDataDownloader._RemoteDataDownloader__getRemoteFile (Runtime class dictionary)
- gui.shared.RemoteDataDownloader._RemoteDataDownloader - **DECLARES_METHOD** -> gui.shared.RemoteDataDownloader._RemoteDataDownloader._RemoteDataDownloader__getFromCache (Runtime class dictionary)
- gui.shared.RemoteDataDownloader._RemoteDataDownloader - **DECLARES_METHOD** -> gui.shared.RemoteDataDownloader._RemoteDataDownloader.getClanVehicleDecal (Runtime class dictionary)
- gui.shared.RemoteDataDownloader - **IMPORTS** -> helpers.threads (Runtime module namespace reference)
- gui.shared.RemoteDataDownloader - **IMPORTS** -> helpers.http (Runtime module namespace reference)
- gui.shared.RemoteDataDownloader._HttpOpenPageJob - **INHERITS** -> helpers.threads.Job (Runtime class __bases__)
- gui.shared.RemoteDataDownloader._HttpOpenPageJob - **DECLARES_METHOD** -> gui.shared.RemoteDataDownloader._HttpOpenPageJob.doWork (Runtime class dictionary)
- gui.shared.RemoteDataDownloader - **IMPORTS** -> http.client (Runtime module namespace reference)
- gui.shared.RemoteDataDownloader._HttpHostDownloader - **INHERITS** -> helpers.threads.ThreadPool (Runtime class __bases__)
- gui.shared.RemoteDataDownloader._HttpHostDownloader - **DECLARES_METHOD** -> gui.shared.RemoteDataDownloader._HttpHostDownloader._createNewWorker (Runtime class dictionary)
- gui.shared.RemoteDataDownloader._LocalCache - **INHERITS** -> helpers.local_cache.ShelfLocalCache (Runtime class __bases__)
- gui.shared.RemoteDataDownloader._LocalCache - **DECLARES_METHOD** -> gui.shared.RemoteDataDownloader._LocalCache.has (Runtime class dictionary)
- gui.shared.RemoteDataDownloader._LocalCache - **DECLARES_METHOD** -> gui.shared.RemoteDataDownloader._LocalCache._put (Runtime class dictionary)
- gui.shared.RemoteDataDownloader._LocalCache - **DECLARES_METHOD** -> gui.shared.RemoteDataDownloader._LocalCache.get (Runtime class dictionary)
- gui.shared.RemoteDataDownloader._LocalCache - **DECLARES_METHOD** -> gui.shared.RemoteDataDownloader._LocalCache.update (Runtime class dictionary)
- gui.shared.RemoteDataDownloader._LocalCache - **DECLARES_METHOD** -> gui.shared.RemoteDataDownloader._LocalCache._get (Runtime class dictionary)
- gui.shared.RemoteDataDownloader._LocalCache - **DECLARES_METHOD** -> gui.shared.RemoteDataDownloader._LocalCache._makeKey (Runtime class dictionary)
- gui.shared.RemoteDataDownloader._LocalCache - **DECLARES_METHOD** -> gui.shared.RemoteDataDownloader._LocalCache.put (Runtime class dictionary)
- gui.shared.RemoteDataDownloader._LocalCache - **DECLARES_METHOD** -> gui.shared.RemoteDataDownloader._LocalCache._Record (Runtime class dictionary)
- gui.shared.RemoteDataDownloader - **IMPORTS** -> py2to3.compat.base64compat (Runtime module namespace reference)
- gui.shared.RemoteDataDownloader._HttpOpenUrlJob - **INHERITS** -> helpers.threads.Job (Runtime class __bases__)
- gui.shared.RemoteDataDownloader._HttpOpenUrlJob - **DECLARES_METHOD** -> gui.shared.RemoteDataDownloader._HttpOpenUrlJob.doWork (Runtime class dictionary)
- gui.shared.RemoteDataDownloader - **IMPORTS** -> threading (Runtime module namespace reference)
- gui.shared.RemoteDataDownloader - **IMPORTS** -> time (Runtime module namespace reference)
- gui.shared.RemoteDataDownloader.LIFE_TIME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.RemoteDataDownloader.LIFE_TIME - **DECLARES_METHOD** -> gui.shared.RemoteDataDownloader.LIFE_TIME.isExpired (Runtime class dictionary)
- gui.shared.RemoteDataDownloader._HttpConnectionWorker - **INHERITS** -> helpers.threads.Worker (Runtime class __bases__)
- gui.shared.RemoteDataDownloader._HttpConnectionWorker - **DECLARES_METHOD** -> gui.shared.RemoteDataDownloader._HttpConnectionWorker.closeConnection (Runtime class dictionary)
- gui.shared.RemoteDataDownloader._HttpConnectionWorker - **DECLARES_METHOD** -> gui.shared.RemoteDataDownloader._HttpConnectionWorker.getConnection (Runtime class dictionary)
- gui.shared.RemoteDataDownloader._HttpConnectionWorker - **DECLARES_METHOD** -> gui.shared.RemoteDataDownloader._HttpConnectionWorker.terminate (Runtime class dictionary)