# helpers.local_cache

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/helpers.local_cache
- **Objects:** 92
- **Updated:** 2026-12-02 11:18:17

## Objects

### helpers.local_cache

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/helpers/local_cache.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "BigWorld", 
    "CacheIO", 
    "CryptIO", 
    "Event", 
    "FileLocalCache", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "Lock", 
    "PickleIO", 
    "RedirectIO", 
    "ShelfLocalCache", 
    "SoftException", 
    "Thread", 
    "Tuple", 
    "ZipIO", 
    "_AsyncIO", 
    "_FileIO", 
    "_ShelveIO", 
    "_ioMutexes", 
    "_open_file", 
    "_readWorker", 
    "_writeWorker", 
    "absolute_import", 
    "base64compat", 
    "basestring", 
    "contextmanager", 
    "defaultdict", 
    "makeFileLocalCachePath", 
    "open", 
    "os", 
    "pickle", 
    "shelve", 
    "unicode_from_utf8", 
    "zlib"
  ]
}

### helpers.local_cache.CacheIO

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "clear", 
    "read", 
    "write"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.local_cache.CacheIO.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.local_cache.CacheIO"
}

### helpers.local_cache.CacheIO.read

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, src)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.local_cache.CacheIO"
}

### helpers.local_cache.CacheIO.write

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dst)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.local_cache.CacheIO"
}

### helpers.local_cache.CryptIO

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_doRead", 
    "_doWrite"
  ], 
  "bases": [
    "helpers.local_cache.RedirectIO"
  ]
}

### helpers.local_cache.CryptIO._doRead

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, src)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.local_cache.CryptIO"
}

### helpers.local_cache.CryptIO._doWrite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dst)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.local_cache.CryptIO"
}

### helpers.local_cache.FileLocalCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_FileLocalCache__internal", 
    "_buildLocalCachePath", 
    "_getCache", 
    "_io", 
    "_ioEnabled", 
    "_onRead", 
    "_setCache", 
    "clear", 
    "onRead", 
    "read", 
    "write"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.local_cache.FileLocalCache._buildLocalCachePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, space, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.local_cache.FileLocalCache"
}

**Additional Topics:** File System and Packages

### helpers.local_cache.FileLocalCache._getCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.local_cache.FileLocalCache"
}

### helpers.local_cache.FileLocalCache._onRead

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, src)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.local_cache.FileLocalCache"
}

### helpers.local_cache.FileLocalCache._setCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.local_cache.FileLocalCache"
}

### helpers.local_cache.FileLocalCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.local_cache.FileLocalCache"
}

### helpers.local_cache.FileLocalCache.read

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.local_cache.FileLocalCache"
}

### helpers.local_cache.FileLocalCache.write

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.local_cache.FileLocalCache"
}

### helpers.local_cache.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### helpers.local_cache.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.local_cache.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### helpers.local_cache.Lock

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

allocate_lock() -> lock object
(allocate() is an obsolete synonym)

Create a new lock object.  See help(LockType) for information about locks.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.local_cache.PickleIO

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_doRead", 
    "_doWrite"
  ], 
  "bases": [
    "helpers.local_cache.RedirectIO"
  ]
}

### helpers.local_cache.PickleIO._doRead

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, src)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.local_cache.PickleIO"
}

### helpers.local_cache.PickleIO._doWrite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dst)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.local_cache.PickleIO"
}

### helpers.local_cache.RedirectIO

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_doRead", 
    "_doWrite", 
    "clear", 
    "read", 
    "write"
  ], 
  "bases": [
    "helpers.local_cache.CacheIO"
  ]
}

### helpers.local_cache.RedirectIO._doRead

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, src)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.local_cache.RedirectIO"
}

### helpers.local_cache.RedirectIO._doWrite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dst)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.local_cache.RedirectIO"
}

### helpers.local_cache.RedirectIO.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.local_cache.RedirectIO"
}

### helpers.local_cache.RedirectIO.read

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, src)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.local_cache.RedirectIO"
}

### helpers.local_cache.RedirectIO.write

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dst)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.local_cache.RedirectIO"
}

### helpers.local_cache.ShelfLocalCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_ShelfLocalCache__clearFlushCb", 
    "_ShelfLocalCache__doFlush", 
    "_ShelfLocalCache__flushCbID", 
    "_ShelfLocalCache__loadFlushCb", 
    "_autoflush", 
    "_cache", 
    "_doRead", 
    "_doWrite", 
    "_io", 
    "_onRead", 
    "clear", 
    "onRead", 
    "read", 
    "write"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.local_cache.ShelfLocalCache._ShelfLocalCache__clearFlushCb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.local_cache.ShelfLocalCache"
}

### helpers.local_cache.ShelfLocalCache._ShelfLocalCache__doFlush

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.local_cache.ShelfLocalCache"
}

### helpers.local_cache.ShelfLocalCache._ShelfLocalCache__loadFlushCb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.local_cache.ShelfLocalCache"
}

### helpers.local_cache.ShelfLocalCache._doRead

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, src)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.local_cache.ShelfLocalCache"
}

### helpers.local_cache.ShelfLocalCache._doWrite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dst)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.local_cache.ShelfLocalCache"
}

### helpers.local_cache.ShelfLocalCache._onRead

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, src)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.local_cache.ShelfLocalCache"
}

### helpers.local_cache.ShelfLocalCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.local_cache.ShelfLocalCache"
}

### helpers.local_cache.ShelfLocalCache.read

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.local_cache.ShelfLocalCache"
}

### helpers.local_cache.ShelfLocalCache.write

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.local_cache.ShelfLocalCache"
}

### helpers.local_cache.SoftException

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

### helpers.local_cache.Thread

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "_Thread__bootstrap", 
    "_Thread__bootstrap_inner", 
    "_Thread__delete", 
    "_Thread__exc_clear", 
    "_Thread__exc_info", 
    "_Thread__initialized", 
    "_Thread__stop", 
    "_block", 
    "_reset_internal_locks", 
    "_set_daemon", 
    "_set_ident", 
    "daemon", 
    "getName", 
    "ident", 
    "isAlive", 
    "isDaemon", 
    "is_alive", 
    "join", 
    "name", 
    "run", 
    "setDaemon", 
    "setName", 
    "start"
  ], 
  "bases": [
    "threading._Verbose"
  ]
}

### helpers.local_cache.Thread._Thread__bootstrap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.local_cache.Thread"
}

### helpers.local_cache.Thread._Thread__bootstrap_inner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.local_cache.Thread"
}

### helpers.local_cache.Thread._Thread__delete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.local_cache.Thread"
}

### helpers.local_cache.Thread._Thread__exc_clear

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

exc_clear() -> None

Clear global information on the current exception.  Subsequent calls to
exc_info() will return (None,None,None) until another exception is raised
in the current thread or the execution stack returns to a frame where
another exception is being handled.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.local_cache.Thread"
}

**Additional Topics:** Client-Server Communication, Logging and Diagnostics

### helpers.local_cache.Thread._Thread__exc_info

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

exc_info() -> (type, value, traceback)

Return information about the most recent exception caught by an except
clause in the current stack frame or in an older stack frame.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.local_cache.Thread"
}

**Additional Topics:** Logging and Diagnostics

### helpers.local_cache.Thread._Thread__stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.local_cache.Thread"
}

### helpers.local_cache.Thread._block

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.local_cache.Thread"
}

### helpers.local_cache.Thread._reset_internal_locks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.local_cache.Thread"
}

### helpers.local_cache.Thread._set_daemon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.local_cache.Thread"
}

### helpers.local_cache.Thread._set_ident

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.local_cache.Thread"
}

### helpers.local_cache.Thread.daemon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "helpers.local_cache.Thread"
}

### helpers.local_cache.Thread.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.local_cache.Thread"
}

### helpers.local_cache.Thread.ident

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.local_cache.Thread"
}

### helpers.local_cache.Thread.isAlive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.local_cache.Thread"
}

### helpers.local_cache.Thread.isDaemon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.local_cache.Thread"
}

### helpers.local_cache.Thread.is_alive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.local_cache.Thread"
}

### helpers.local_cache.Thread.join

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.local_cache.Thread"
}

### helpers.local_cache.Thread.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "helpers.local_cache.Thread"
}

### helpers.local_cache.Thread.run

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.local_cache.Thread"
}

### helpers.local_cache.Thread.setDaemon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, daemonic)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.local_cache.Thread"
}

### helpers.local_cache.Thread.setName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.local_cache.Thread"
}

### helpers.local_cache.Thread.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.local_cache.Thread"
}

### helpers.local_cache.Tuple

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

### helpers.local_cache.Tuple._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.local_cache.Tuple"
}

### helpers.local_cache.ZipIO

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_doRead", 
    "_doWrite"
  ], 
  "bases": [
    "helpers.local_cache.RedirectIO"
  ]
}

### helpers.local_cache.ZipIO._doRead

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, src)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.local_cache.ZipIO"
}

### helpers.local_cache.ZipIO._doWrite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dst)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.local_cache.ZipIO"
}

### helpers.local_cache._AsyncIO

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_doRead", 
    "_doWrite", 
    "clear", 
    "read", 
    "write"
  ], 
  "bases": [
    "helpers.local_cache.RedirectIO"
  ]
}

**Additional Topics:** Client-Server Communication

### helpers.local_cache._AsyncIO._doRead

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, src)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.local_cache._AsyncIO"
}

**Additional Topics:** Client-Server Communication

### helpers.local_cache._AsyncIO._doWrite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dst)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.local_cache._AsyncIO"
}

**Additional Topics:** Client-Server Communication

### helpers.local_cache._AsyncIO.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.local_cache._AsyncIO"
}

**Additional Topics:** Client-Server Communication

### helpers.local_cache._AsyncIO.read

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, src)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.local_cache._AsyncIO"
}

**Additional Topics:** Client-Server Communication

### helpers.local_cache._AsyncIO.write

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dst)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.local_cache._AsyncIO"
}

**Additional Topics:** Client-Server Communication

### helpers.local_cache._FileIO

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_FileIO__internal", 
    "_doRead", 
    "_doWrite"
  ], 
  "bases": [
    "helpers.local_cache.RedirectIO"
  ]
}

### helpers.local_cache._FileIO._doRead

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, src)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.local_cache._FileIO"
}

### helpers.local_cache._FileIO._doWrite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dst)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.local_cache._FileIO"
}

### helpers.local_cache._ShelveIO

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_doRead", 
    "_doWrite", 
    "clear", 
    "write"
  ], 
  "bases": [
    "helpers.local_cache.RedirectIO"
  ]
}

### helpers.local_cache._ShelveIO._doRead

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, src)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.local_cache._ShelveIO"
}

### helpers.local_cache._ShelveIO._doWrite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.local_cache._ShelveIO"
}

### helpers.local_cache._ShelveIO.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.local_cache._ShelveIO"
}

### helpers.local_cache._ShelveIO.write

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dst)

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.local_cache._ShelveIO"
}

### helpers.local_cache._open_file

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.local_cache._readWorker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (uniqueID, io, callback)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.local_cache._writeWorker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (uniqueID, io, dst)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.local_cache.basestring

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Type basestring cannot be instantiated; it is the base for str and unicode.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Localization and Text

### helpers.local_cache.contextmanager

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text

### helpers.local_cache.defaultdict

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Client-Server Communication

### helpers.local_cache.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "helpers.local_cache.defaultdict"
}

### helpers.local_cache.makeFileLocalCachePath

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** File System and Packages

### helpers.local_cache.open

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Open file and return a stream.  Raise IOError upon failure.

file is either a text or byte string giving the name (and the path
if the file isn't in the current working directory) of the file to
be opened or an integer file descriptor of the file to be
wrapped. (If a file descriptor is given, it is closed when the
returned I/O object is closed, unless closefd is set to False.)

mode is an optional string that specifies the mode in which the file
is opened. It defaults to 'r' which means open for reading in text
mode.  Other common values are 'w' for writing (truncating the file if
it already exists), and 'a' for appending (which on some Unix systems,
means that all writes append to the end of the file regardless of the
current seek position). In text mode, if encoding is not specified the
encoding used is platform dependent. (For reading and writing raw
bytes use binary mode and leave encoding unspecified.) The available
modes are:

========= ===============================================================
Character Meaning
--------- ---------------------------------------------------------------
'r'       open for reading (default)
'w'       open for writing, truncating the file first
'a'       open for writing, appending to the end of the file if it exists
'b'       binary mode
't'       text mode (default)
'+'       open a disk file for updating (reading and writing)
'U'       universal newline mode (for backwards compatibility; unneeded
          for new code)
========= ===============================================================

The default mode is 'rt' (open for reading text). For binary random
access, the mode 'w+b' opens and truncates the file to 0 bytes, while
'r+b' opens the file without truncation.

Python distinguishes between files opened in binary and text modes,
even when the underlying operating system doesn't. Files opened in
binary mode (appending 'b' to the mode argument) return contents as
bytes objects without any decoding. In text mode (the

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** File System and Packages, Platform and System Integration, Battle Modes and Scenarios, Localization and Text

### helpers.local_cache.unicode_from_utf8

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text

## Relationships

- helpers.local_cache.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- helpers.local_cache.defaultdict - **DECLARES_METHOD** -> helpers.local_cache.defaultdict.copy (Runtime class dictionary)
- helpers.local_cache.FileLocalCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.local_cache.FileLocalCache - **DECLARES_METHOD** -> helpers.local_cache.FileLocalCache._onRead (Runtime class dictionary)
- helpers.local_cache.FileLocalCache - **DECLARES_METHOD** -> helpers.local_cache.FileLocalCache.read (Runtime class dictionary)
- helpers.local_cache.FileLocalCache - **DECLARES_METHOD** -> helpers.local_cache.FileLocalCache.clear (Runtime class dictionary)
- helpers.local_cache.FileLocalCache - **DECLARES_METHOD** -> helpers.local_cache.FileLocalCache.write (Runtime class dictionary)
- helpers.local_cache.FileLocalCache - **DECLARES_METHOD** -> helpers.local_cache.FileLocalCache._buildLocalCachePath (Runtime class dictionary)
- helpers.local_cache.FileLocalCache - **DECLARES_METHOD** -> helpers.local_cache.FileLocalCache._getCache (Runtime class dictionary)
- helpers.local_cache.FileLocalCache - **DECLARES_METHOD** -> helpers.local_cache.FileLocalCache._setCache (Runtime class dictionary)
- helpers.local_cache.ShelfLocalCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.local_cache.ShelfLocalCache - **DECLARES_METHOD** -> helpers.local_cache.ShelfLocalCache._onRead (Runtime class dictionary)
- helpers.local_cache.ShelfLocalCache - **DECLARES_METHOD** -> helpers.local_cache.ShelfLocalCache._ShelfLocalCache__doFlush (Runtime class dictionary)
- helpers.local_cache.ShelfLocalCache - **DECLARES_METHOD** -> helpers.local_cache.ShelfLocalCache._ShelfLocalCache__loadFlushCb (Runtime class dictionary)
- helpers.local_cache.ShelfLocalCache - **DECLARES_METHOD** -> helpers.local_cache.ShelfLocalCache.read (Runtime class dictionary)
- helpers.local_cache.ShelfLocalCache - **DECLARES_METHOD** -> helpers.local_cache.ShelfLocalCache.clear (Runtime class dictionary)
- helpers.local_cache.ShelfLocalCache - **DECLARES_METHOD** -> helpers.local_cache.ShelfLocalCache.write (Runtime class dictionary)
- helpers.local_cache.ShelfLocalCache - **DECLARES_METHOD** -> helpers.local_cache.ShelfLocalCache._doWrite (Runtime class dictionary)
- helpers.local_cache.ShelfLocalCache - **DECLARES_METHOD** -> helpers.local_cache.ShelfLocalCache._doRead (Runtime class dictionary)
- helpers.local_cache.ShelfLocalCache - **DECLARES_METHOD** -> helpers.local_cache.ShelfLocalCache._ShelfLocalCache__clearFlushCb (Runtime class dictionary)
- helpers.local_cache.Thread - **INHERITS** -> threading._Verbose (Runtime class __bases__)
- helpers.local_cache.Thread - **DECLARES_METHOD** -> helpers.local_cache.Thread.run (Runtime class dictionary)
- helpers.local_cache.Thread - **DECLARES_METHOD** -> helpers.local_cache.Thread.setName (Runtime class dictionary)
- helpers.local_cache.Thread - **DECLARES_PROPERTY** -> helpers.local_cache.Thread._block (Runtime property descriptor)
- helpers.local_cache.Thread - **DECLARES_METHOD** -> helpers.local_cache.Thread._Thread__bootstrap (Runtime class dictionary)
- helpers.local_cache.Thread - **DECLARES_METHOD** -> helpers.local_cache.Thread.setDaemon (Runtime class dictionary)
- helpers.local_cache.Thread - **DECLARES_METHOD** -> helpers.local_cache.Thread.isDaemon (Runtime class dictionary)
- helpers.local_cache.Thread - **DECLARES_METHOD** -> helpers.local_cache.Thread.isAlive (Runtime class dictionary)
- helpers.local_cache.Thread - **DECLARES_METHOD** -> helpers.local_cache.Thread._Thread__exc_clear (Runtime class dictionary)
- helpers.local_cache.Thread - **DECLARES_METHOD** -> helpers.local_cache.Thread._set_daemon (Runtime class dictionary)
- helpers.local_cache.Thread - **DECLARES_PROPERTY** -> helpers.local_cache.Thread.daemon (Runtime property descriptor)
- helpers.local_cache.Thread - **DECLARES_PROPERTY** -> helpers.local_cache.Thread.ident (Runtime property descriptor)
- helpers.local_cache.Thread - **DECLARES_METHOD** -> helpers.local_cache.Thread.join (Runtime class dictionary)
- helpers.local_cache.Thread - **DECLARES_PROPERTY** -> helpers.local_cache.Thread.name (Runtime property descriptor)
- helpers.local_cache.Thread - **DECLARES_METHOD** -> helpers.local_cache.Thread.start (Runtime class dictionary)
- helpers.local_cache.Thread - **DECLARES_METHOD** -> helpers.local_cache.Thread._Thread__bootstrap_inner (Runtime class dictionary)
- helpers.local_cache.Thread - **DECLARES_METHOD** -> helpers.local_cache.Thread.getName (Runtime class dictionary)
- helpers.local_cache.Thread - **DECLARES_METHOD** -> helpers.local_cache.Thread._set_ident (Runtime class dictionary)
- helpers.local_cache.Thread - **DECLARES_METHOD** -> helpers.local_cache.Thread._Thread__exc_info (Runtime class dictionary)
- helpers.local_cache.Thread - **DECLARES_METHOD** -> helpers.local_cache.Thread._Thread__delete (Runtime class dictionary)
- helpers.local_cache.Thread - **DECLARES_METHOD** -> helpers.local_cache.Thread.is_alive (Runtime class dictionary)
- helpers.local_cache.Thread - **DECLARES_METHOD** -> helpers.local_cache.Thread._reset_internal_locks (Runtime class dictionary)
- helpers.local_cache.Thread - **DECLARES_METHOD** -> helpers.local_cache.Thread._Thread__stop (Runtime class dictionary)
- helpers.local_cache - **IMPORTS** -> py2to3.compat.base64compat (Runtime module namespace reference)
- helpers.local_cache.CryptIO - **INHERITS** -> helpers.local_cache.RedirectIO (Runtime class __bases__)
- helpers.local_cache.CryptIO - **DECLARES_METHOD** -> helpers.local_cache.CryptIO._doWrite (Runtime class dictionary)
- helpers.local_cache.CryptIO - **DECLARES_METHOD** -> helpers.local_cache.CryptIO._doRead (Runtime class dictionary)
- helpers.local_cache.ZipIO - **INHERITS** -> helpers.local_cache.RedirectIO (Runtime class __bases__)
- helpers.local_cache.ZipIO - **DECLARES_METHOD** -> helpers.local_cache.ZipIO._doWrite (Runtime class dictionary)
- helpers.local_cache.ZipIO - **DECLARES_METHOD** -> helpers.local_cache.ZipIO._doRead (Runtime class dictionary)
- helpers.local_cache._FileIO - **INHERITS** -> helpers.local_cache.RedirectIO (Runtime class __bases__)
- helpers.local_cache._FileIO - **DECLARES_METHOD** -> helpers.local_cache._FileIO._doWrite (Runtime class dictionary)
- helpers.local_cache._FileIO - **DECLARES_METHOD** -> helpers.local_cache._FileIO._doRead (Runtime class dictionary)
- helpers.local_cache - **IMPORTS** -> future.moves.pickle (Runtime module namespace reference)
- helpers.local_cache._ShelveIO - **INHERITS** -> helpers.local_cache.RedirectIO (Runtime class __bases__)
- helpers.local_cache._ShelveIO - **DECLARES_METHOD** -> helpers.local_cache._ShelveIO.write (Runtime class dictionary)
- helpers.local_cache._ShelveIO - **DECLARES_METHOD** -> helpers.local_cache._ShelveIO._doWrite (Runtime class dictionary)
- helpers.local_cache._ShelveIO - **DECLARES_METHOD** -> helpers.local_cache._ShelveIO._doRead (Runtime class dictionary)
- helpers.local_cache._ShelveIO - **DECLARES_METHOD** -> helpers.local_cache._ShelveIO.clear (Runtime class dictionary)
- helpers.local_cache.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- helpers.local_cache.CacheIO - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.local_cache.CacheIO - **DECLARES_METHOD** -> helpers.local_cache.CacheIO.write (Runtime class dictionary)
- helpers.local_cache.CacheIO - **DECLARES_METHOD** -> helpers.local_cache.CacheIO.read (Runtime class dictionary)
- helpers.local_cache.CacheIO - **DECLARES_METHOD** -> helpers.local_cache.CacheIO.clear (Runtime class dictionary)
- helpers.local_cache.basestring - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.local_cache._AsyncIO - **INHERITS** -> helpers.local_cache.RedirectIO (Runtime class __bases__)
- helpers.local_cache._AsyncIO - **DECLARES_METHOD** -> helpers.local_cache._AsyncIO.write (Runtime class dictionary)
- helpers.local_cache._AsyncIO - **DECLARES_METHOD** -> helpers.local_cache._AsyncIO._doWrite (Runtime class dictionary)
- helpers.local_cache._AsyncIO - **DECLARES_METHOD** -> helpers.local_cache._AsyncIO._doRead (Runtime class dictionary)
- helpers.local_cache._AsyncIO - **DECLARES_METHOD** -> helpers.local_cache._AsyncIO.read (Runtime class dictionary)
- helpers.local_cache._AsyncIO - **DECLARES_METHOD** -> helpers.local_cache._AsyncIO.clear (Runtime class dictionary)
- helpers.local_cache.Tuple - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- helpers.local_cache.Tuple - **DECLARES_METHOD** -> helpers.local_cache.Tuple._gorg (Runtime class dictionary)
- helpers.local_cache - **IMPORTS** -> zlib (Runtime module namespace reference)
- helpers.local_cache.PickleIO - **INHERITS** -> helpers.local_cache.RedirectIO (Runtime class __bases__)
- helpers.local_cache.PickleIO - **DECLARES_METHOD** -> helpers.local_cache.PickleIO._doWrite (Runtime class dictionary)
- helpers.local_cache.PickleIO - **DECLARES_METHOD** -> helpers.local_cache.PickleIO._doRead (Runtime class dictionary)
- helpers.local_cache.RedirectIO - **INHERITS** -> helpers.local_cache.CacheIO (Runtime class __bases__)
- helpers.local_cache.RedirectIO - **DECLARES_METHOD** -> helpers.local_cache.RedirectIO.write (Runtime class dictionary)
- helpers.local_cache.RedirectIO - **DECLARES_METHOD** -> helpers.local_cache.RedirectIO._doWrite (Runtime class dictionary)
- helpers.local_cache.RedirectIO - **DECLARES_METHOD** -> helpers.local_cache.RedirectIO._doRead (Runtime class dictionary)
- helpers.local_cache.RedirectIO - **DECLARES_METHOD** -> helpers.local_cache.RedirectIO.read (Runtime class dictionary)
- helpers.local_cache.RedirectIO - **DECLARES_METHOD** -> helpers.local_cache.RedirectIO.clear (Runtime class dictionary)
- helpers.local_cache - **IMPORTS** -> shelve (Runtime module namespace reference)
- helpers.local_cache - **IMPORTS** -> os (Runtime module namespace reference)
- helpers.local_cache - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- helpers.local_cache - **IMPORTS** -> Event (Runtime module namespace reference)