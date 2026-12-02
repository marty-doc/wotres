# logging

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Logging and Diagnostics
- **Identifier:** REPL://module/logging
- **Objects:** 134
- **Updated:** 2026-12-02 11:21:42

## Objects

### logging

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/Lib/logging/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 90, 
  "attribute_names": [
    "BASIC_FORMAT", 
    "BufferingFormatter", 
    "CRITICAL", 
    "DEBUG", 
    "ERROR", 
    "FATAL", 
    "FileHandler", 
    "Filter", 
    "Filterer", 
    "Formatter", 
    "Handler", 
    "INFO", 
    "LogRecord", 
    "Logger", 
    "LoggerAdapter", 
    "Manager", 
    "NOTSET", 
    "NullHandler", 
    "PlaceHolder", 
    "RootLogger", 
    "StreamHandler", 
    "WARN", 
    "WARNING", 
    "_acquireLock", 
    "_addHandlerRef", 
    "_checkLevel", 
    "_defaultFormatter", 
    "_handlerList", 
    "_handlers", 
    "_levelNames", 
    "_lock", 
    "_loggerClass", 
    "_releaseLock", 
    "_removeHandlerRef", 
    "_showwarning", 
    "_srcfile", 
    "_startTime", 
    "_unicode", 
    "_warnings_showwarning", 
    "addLevelName", 
    "atexit", 
    "basicConfig", 
    "cStringIO", 
    "captureWarnings", 
    "codecs", 
    "collections", 
    "config", 
    "critical", 
    "currentframe", 
    "debug", 
    "disable", 
    "error", 
    "exception", 
    "fatal", 
    "getLevelName", 
    "getLogger", 
    "getLoggerClass", 
    "handlers", 
    "info", 
    "log", 
    "logMultiprocessing", 
    "logProcesses", 
    "logThreads", 
    "makeLogRecord", 
    "os", 
    "raiseExceptions", 
    "root", 
    "setLoggerClass", 
    "shutdown", 
    "sys", 
    "thread", 
    "threading", 
    "time", 
    "traceback", 
    "warn", 
    "warning", 
    "warnings", 
    "weakref"
  ]
}

**Additional Topics:** Equipment and Consumables

### logging.BASIC_FORMAT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

%(levelname)s:%(name)s:%(message)s

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### logging.BufferingFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "format", 
    "formatFooter", 
    "formatHeader"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### logging.BufferingFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, records)

**Attributes and Metadata (JSON):**

{
  "owner_class": "logging.BufferingFormatter"
}

**Additional Topics:** Equipment and Consumables

### logging.BufferingFormatter.formatFooter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, records)

**Attributes and Metadata (JSON):**

{
  "owner_class": "logging.BufferingFormatter"
}

**Additional Topics:** Equipment and Consumables

### logging.BufferingFormatter.formatHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, records)

**Attributes and Metadata (JSON):**

{
  "owner_class": "logging.BufferingFormatter"
}

**Additional Topics:** Equipment and Consumables

### logging.CRITICAL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

50

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### logging.DEBUG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### logging.ERROR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

40

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### logging.FATAL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

50

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### logging.FileHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_open", 
    "close", 
    "emit"
  ], 
  "bases": [
    "logging.StreamHandler"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### logging.FileHandler._open

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "logging.FileHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### logging.FileHandler.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "logging.FileHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### logging.FileHandler.emit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, record)

**Attributes and Metadata (JSON):**

{
  "owner_class": "logging.FileHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### logging.Filter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "filter"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### logging.Filter.filter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, record)

**Attributes and Metadata (JSON):**

{
  "owner_class": "logging.Filter"
}

**Additional Topics:** Equipment and Consumables

### logging.Filterer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "addFilter", 
    "filter", 
    "removeFilter"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### logging.Filterer.addFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "logging.Filterer"
}

**Additional Topics:** Equipment and Consumables

### logging.Filterer.filter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, record)

**Attributes and Metadata (JSON):**

{
  "owner_class": "logging.Filterer"
}

**Additional Topics:** Equipment and Consumables

### logging.Filterer.removeFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "logging.Filterer"
}

**Additional Topics:** Equipment and Consumables

### logging.Formatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "converter", 
    "format", 
    "formatException", 
    "formatTime", 
    "usesTime"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### logging.Formatter.converter

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

localtime([seconds]) -> (tm_year,tm_mon,tm_mday,tm_hour,tm_min,
                          tm_sec,tm_wday,tm_yday,tm_isdst)

Convert seconds since the Epoch to a time tuple expressing local time.
When 'seconds' is not passed in, convert the current time instead.

**Attributes and Metadata (JSON):**

{
  "owner_class": "logging.Formatter"
}

**Additional Topics:** Equipment and Consumables

### logging.Formatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, record)

**Attributes and Metadata (JSON):**

{
  "owner_class": "logging.Formatter"
}

**Additional Topics:** Equipment and Consumables

### logging.Formatter.formatException

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ei)

**Attributes and Metadata (JSON):**

{
  "owner_class": "logging.Formatter"
}

**Additional Topics:** Equipment and Consumables

### logging.Formatter.formatTime

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "logging.Formatter"
}

**Additional Topics:** Equipment and Consumables

### logging.Formatter.usesTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "logging.Formatter"
}

**Additional Topics:** Equipment and Consumables

### logging.Handler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "acquire", 
    "close", 
    "createLock", 
    "emit", 
    "flush", 
    "format", 
    "get_name", 
    "handle", 
    "handleError", 
    "name", 
    "release", 
    "setFormatter", 
    "setLevel", 
    "set_name"
  ], 
  "bases": [
    "logging.Filterer"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### logging.Handler.acquire

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "logging.Handler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### logging.Handler.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "logging.Handler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### logging.Handler.createLock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "logging.Handler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### logging.Handler.emit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, record)

**Attributes and Metadata (JSON):**

{
  "owner_class": "logging.Handler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### logging.Handler.flush

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "logging.Handler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### logging.Handler.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, record)

**Attributes and Metadata (JSON):**

{
  "owner_class": "logging.Handler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### logging.Handler.get_name

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "logging.Handler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### logging.Handler.handle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, record)

**Attributes and Metadata (JSON):**

{
  "owner_class": "logging.Handler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### logging.Handler.handleError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, record)

**Attributes and Metadata (JSON):**

{
  "owner_class": "logging.Handler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### logging.Handler.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "logging.Handler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### logging.Handler.release

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "logging.Handler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### logging.Handler.setFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fmt)

**Attributes and Metadata (JSON):**

{
  "owner_class": "logging.Handler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### logging.Handler.setLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "logging.Handler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### logging.Handler.set_name

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "logging.Handler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### logging.INFO

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

20

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### logging.LogRecord

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getMessage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### logging.LogRecord.getMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "logging.LogRecord"
}

**Additional Topics:** Equipment and Consumables

### logging.Logger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "_log", 
    "addHandler", 
    "callHandlers", 
    "critical", 
    "debug", 
    "error", 
    "exception", 
    "fatal", 
    "findCaller", 
    "getChild", 
    "getEffectiveLevel", 
    "handle", 
    "info", 
    "isEnabledFor", 
    "log", 
    "makeRecord", 
    "manager", 
    "removeHandler", 
    "root", 
    "setLevel", 
    "warn", 
    "warning"
  ], 
  "bases": [
    "logging.Filterer"
  ]
}

**Additional Topics:** Equipment and Consumables

### logging.Logger._log

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "logging.Logger"
}

**Additional Topics:** Equipment and Consumables

### logging.Logger.addHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hdlr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "logging.Logger"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### logging.Logger.callHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, record)

**Attributes and Metadata (JSON):**

{
  "owner_class": "logging.Logger"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### logging.Logger.critical

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "logging.Logger"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### logging.Logger.debug

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "logging.Logger"
}

### logging.Logger.error

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "logging.Logger"
}

**Additional Topics:** Equipment and Consumables

### logging.Logger.exception

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "logging.Logger"
}

### logging.Logger.fatal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "logging.Logger"
}

**Additional Topics:** Equipment and Consumables

### logging.Logger.findCaller

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "logging.Logger"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### logging.Logger.getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, suffix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "logging.Logger"
}

**Additional Topics:** Equipment and Consumables

### logging.Logger.getEffectiveLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "logging.Logger"
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### logging.Logger.handle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, record)

**Attributes and Metadata (JSON):**

{
  "owner_class": "logging.Logger"
}

**Additional Topics:** Equipment and Consumables

### logging.Logger.info

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "logging.Logger"
}

**Additional Topics:** Equipment and Consumables

### logging.Logger.isEnabledFor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "logging.Logger"
}

**Additional Topics:** Equipment and Consumables

### logging.Logger.log

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level, msg, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "logging.Logger"
}

### logging.Logger.makeRecord

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "logging.Logger"
}

**Additional Topics:** Equipment and Consumables

### logging.Logger.removeHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hdlr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "logging.Logger"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### logging.Logger.setLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "logging.Logger"
}

**Additional Topics:** Equipment and Consumables

### logging.Logger.warn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "logging.Logger"
}

**Additional Topics:** Equipment and Consumables

### logging.Logger.warning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "logging.Logger"
}

### logging.LoggerAdapter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "critical", 
    "debug", 
    "error", 
    "exception", 
    "info", 
    "isEnabledFor", 
    "log", 
    "process", 
    "warning"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### logging.LoggerAdapter.critical

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "logging.LoggerAdapter"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### logging.LoggerAdapter.debug

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "logging.LoggerAdapter"
}

### logging.LoggerAdapter.error

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "logging.LoggerAdapter"
}

**Additional Topics:** Equipment and Consumables

### logging.LoggerAdapter.exception

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "logging.LoggerAdapter"
}

### logging.LoggerAdapter.info

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "logging.LoggerAdapter"
}

**Additional Topics:** Equipment and Consumables

### logging.LoggerAdapter.isEnabledFor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "logging.LoggerAdapter"
}

**Additional Topics:** Equipment and Consumables

### logging.LoggerAdapter.log

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level, msg, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "logging.LoggerAdapter"
}

### logging.LoggerAdapter.process

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg, kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "logging.LoggerAdapter"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### logging.LoggerAdapter.warning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "logging.LoggerAdapter"
}

### logging.Manager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_fixupChildren", 
    "_fixupParents", 
    "getLogger", 
    "setLoggerClass"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### logging.Manager._fixupChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ph, alogger)

**Attributes and Metadata (JSON):**

{
  "owner_class": "logging.Manager"
}

**Additional Topics:** Equipment and Consumables

### logging.Manager._fixupParents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alogger)

**Attributes and Metadata (JSON):**

{
  "owner_class": "logging.Manager"
}

**Additional Topics:** Equipment and Consumables

### logging.Manager.getLogger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "logging.Manager"
}

**Additional Topics:** Equipment and Consumables

### logging.Manager.setLoggerClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, klass)

**Attributes and Metadata (JSON):**

{
  "owner_class": "logging.Manager"
}

**Additional Topics:** Equipment and Consumables

### logging.NOTSET

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### logging.NullHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "createLock", 
    "emit", 
    "handle"
  ], 
  "bases": [
    "logging.Handler"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### logging.NullHandler.createLock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "logging.NullHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### logging.NullHandler.emit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, record)

**Attributes and Metadata (JSON):**

{
  "owner_class": "logging.NullHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### logging.NullHandler.handle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, record)

**Attributes and Metadata (JSON):**

{
  "owner_class": "logging.NullHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### logging.PlaceHolder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "append"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### logging.PlaceHolder.append

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alogger)

**Attributes and Metadata (JSON):**

{
  "owner_class": "logging.PlaceHolder"
}

**Additional Topics:** Equipment and Consumables

### logging.RootLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "logging.Logger"
  ]
}

**Additional Topics:** Equipment and Consumables

### logging.StreamHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "emit", 
    "flush"
  ], 
  "bases": [
    "logging.Handler"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### logging.StreamHandler.emit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, record)

**Attributes and Metadata (JSON):**

{
  "owner_class": "logging.StreamHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### logging.StreamHandler.flush

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "logging.StreamHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### logging.WARN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

30

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### logging.WARNING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

30

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### logging._acquireLock

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### logging._addHandlerRef

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (handler)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### logging._checkLevel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (level)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### logging._defaultFormatter

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_fmt", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "datefmt", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "logging.Formatter"
}

**Additional Topics:** Equipment and Consumables

### logging._lock

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "_RLock__owner", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_RLock__count", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_RLock__block", 
      "type": "thread.lock"
    }
  ], 
  "class": "threading._RLock"
}

**Additional Topics:** Equipment and Consumables

### logging._loggerClass

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "HACK", 
    "NOTICE", 
    "TRACE", 
    "hack", 
    "notice", 
    "trace"
  ], 
  "bases": [
    "logging.Logger"
  ]
}

**Additional Topics:** Equipment and Consumables

### logging._loggerClass.hack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg, *args, **kw)

**Attributes and Metadata (JSON):**

{
  "owner_class": "logging._loggerClass"
}

**Additional Topics:** Equipment and Consumables

### logging._loggerClass.notice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg, *args, **kw)

**Attributes and Metadata (JSON):**

{
  "owner_class": "logging._loggerClass"
}

**Additional Topics:** Equipment and Consumables

### logging._loggerClass.trace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg, *args, **kw)

**Attributes and Metadata (JSON):**

{
  "owner_class": "logging._loggerClass"
}

**Additional Topics:** Equipment and Consumables

### logging._releaseLock

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### logging._removeHandlerRef

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (wr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### logging._showwarning

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### logging._srcfile

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

scripts\common\lib\logging\__init__.py

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### logging._startTime

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1796198596.84

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables

### logging._unicode

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### logging._warnings_showwarning

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### logging.addLevelName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (level, levelName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### logging.basicConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (**kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### logging.captureWarnings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (capture)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### logging.critical

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### logging.currentframe

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### logging.debug

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### logging.disable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (level)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### logging.error

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### logging.exception

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### logging.fatal

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### logging.getLevelName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (level)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### logging.getLogger

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### logging.getLoggerClass

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### logging.info

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### logging.log

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (level, msg, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### logging.logMultiprocessing

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### logging.logProcesses

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### logging.logThreads

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### logging.makeLogRecord

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dict)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### logging.raiseExceptions

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### logging.root

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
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
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "logging.RootLogger"
}

**Additional Topics:** Equipment and Consumables

### logging.setLoggerClass

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (klass)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### logging.shutdown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (handlerList=[<weakref at 00000000451F5138; to 'BWLogRedirectionHandler' at 00000000451F6448>)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### logging.warn

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### logging.warning

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- logging - **IMPORTS** -> cStringIO (Runtime module namespace reference)
- logging - **IMPORTS** -> codecs (Runtime module namespace reference)
- logging.Filterer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- logging.Filterer - **DECLARES_METHOD** -> logging.Filterer.filter (Runtime class dictionary)
- logging.Filterer - **DECLARES_METHOD** -> logging.Filterer.removeFilter (Runtime class dictionary)
- logging.Filterer - **DECLARES_METHOD** -> logging.Filterer.addFilter (Runtime class dictionary)
- logging._loggerClass - **INHERITS** -> logging.Logger (Runtime class __bases__)
- logging._loggerClass - **DECLARES_METHOD** -> logging._loggerClass.trace (Runtime class dictionary)
- logging._loggerClass - **DECLARES_METHOD** -> logging._loggerClass.notice (Runtime class dictionary)
- logging._loggerClass - **DECLARES_METHOD** -> logging._loggerClass.hack (Runtime class dictionary)
- logging.Handler - **INHERITS** -> logging.Filterer (Runtime class __bases__)
- logging.Handler - **DECLARES_METHOD** -> logging.Handler.acquire (Runtime class dictionary)
- logging.Handler - **DECLARES_METHOD** -> logging.Handler.handle (Runtime class dictionary)
- logging.Handler - **DECLARES_METHOD** -> logging.Handler.format (Runtime class dictionary)
- logging.Handler - **DECLARES_METHOD** -> logging.Handler.setLevel (Runtime class dictionary)
- logging.Handler - **DECLARES_METHOD** -> logging.Handler.handleError (Runtime class dictionary)
- logging.Handler - **DECLARES_METHOD** -> logging.Handler.flush (Runtime class dictionary)
- logging.Handler - **DECLARES_METHOD** -> logging.Handler.close (Runtime class dictionary)
- logging.Handler - **DECLARES_METHOD** -> logging.Handler.set_name (Runtime class dictionary)
- logging.Handler - **DECLARES_PROPERTY** -> logging.Handler.name (Runtime property descriptor)
- logging.Handler - **DECLARES_METHOD** -> logging.Handler.get_name (Runtime class dictionary)
- logging.Handler - **DECLARES_METHOD** -> logging.Handler.createLock (Runtime class dictionary)
- logging.Handler - **DECLARES_METHOD** -> logging.Handler.setFormatter (Runtime class dictionary)
- logging.Handler - **DECLARES_METHOD** -> logging.Handler.release (Runtime class dictionary)
- logging.Handler - **DECLARES_METHOD** -> logging.Handler.emit (Runtime class dictionary)
- logging.LogRecord - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- logging.LogRecord - **DECLARES_METHOD** -> logging.LogRecord.getMessage (Runtime class dictionary)
- logging - **IMPORTS** -> logging.handlers (Runtime module namespace reference)
- logging.Formatter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- logging.Formatter - **DECLARES_METHOD** -> logging.Formatter.formatException (Runtime class dictionary)
- logging.Formatter - **DECLARES_METHOD** -> logging.Formatter.formatTime (Runtime class dictionary)
- logging.Formatter - **DECLARES_METHOD** -> logging.Formatter.converter (Runtime class dictionary)
- logging.Formatter - **DECLARES_METHOD** -> logging.Formatter.format (Runtime class dictionary)
- logging.Formatter - **DECLARES_METHOD** -> logging.Formatter.usesTime (Runtime class dictionary)
- logging.Logger - **INHERITS** -> logging.Filterer (Runtime class __bases__)
- logging.Logger - **DECLARES_METHOD** -> logging.Logger.handle (Runtime class dictionary)
- logging.Logger - **DECLARES_METHOD** -> logging.Logger.setLevel (Runtime class dictionary)
- logging.Logger - **DECLARES_METHOD** -> logging.Logger.warn (Runtime class dictionary)
- logging.Logger - **DECLARES_METHOD** -> logging.Logger.findCaller (Runtime class dictionary)
- logging.Logger - **DECLARES_METHOD** -> logging.Logger.warning (Runtime class dictionary)
- logging.Logger - **DECLARES_METHOD** -> logging.Logger._log (Runtime class dictionary)
- logging.Logger - **DECLARES_METHOD** -> logging.Logger.isEnabledFor (Runtime class dictionary)
- logging.Logger - **DECLARES_METHOD** -> logging.Logger.getEffectiveLevel (Runtime class dictionary)
- logging.Logger - **DECLARES_METHOD** -> logging.Logger.makeRecord (Runtime class dictionary)
- logging.Logger - **DECLARES_METHOD** -> logging.Logger.info (Runtime class dictionary)
- logging.Logger - **DECLARES_METHOD** -> logging.Logger.exception (Runtime class dictionary)
- logging.Logger - **DECLARES_METHOD** -> logging.Logger.log (Runtime class dictionary)
- logging.Logger - **DECLARES_METHOD** -> logging.Logger.addHandler (Runtime class dictionary)
- logging.Logger - **DECLARES_METHOD** -> logging.Logger.removeHandler (Runtime class dictionary)
- logging.Logger - **DECLARES_METHOD** -> logging.Logger.callHandlers (Runtime class dictionary)
- logging.Logger - **DECLARES_METHOD** -> logging.Logger.critical (Runtime class dictionary)
- logging.Logger - **DECLARES_METHOD** -> logging.Logger.getChild (Runtime class dictionary)
- logging.Logger - **DECLARES_METHOD** -> logging.Logger.error (Runtime class dictionary)
- logging.Logger - **DECLARES_METHOD** -> logging.Logger.debug (Runtime class dictionary)
- logging.Logger - **DECLARES_METHOD** -> logging.Logger.fatal (Runtime class dictionary)
- logging.Filter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- logging.Filter - **DECLARES_METHOD** -> logging.Filter.filter (Runtime class dictionary)
- logging.FileHandler - **INHERITS** -> logging.StreamHandler (Runtime class __bases__)
- logging.FileHandler - **DECLARES_METHOD** -> logging.FileHandler._open (Runtime class dictionary)
- logging.FileHandler - **DECLARES_METHOD** -> logging.FileHandler.close (Runtime class dictionary)
- logging.FileHandler - **DECLARES_METHOD** -> logging.FileHandler.emit (Runtime class dictionary)
- logging - **EXPOSES_RUNTIME_INSTANCE** -> threading._RLock (Instance found in module global namespace)
- logging.Manager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- logging.Manager - **DECLARES_METHOD** -> logging.Manager._fixupChildren (Runtime class dictionary)
- logging.Manager - **DECLARES_METHOD** -> logging.Manager.getLogger (Runtime class dictionary)
- logging.Manager - **DECLARES_METHOD** -> logging.Manager.setLoggerClass (Runtime class dictionary)
- logging.Manager - **DECLARES_METHOD** -> logging.Manager._fixupParents (Runtime class dictionary)
- logging - **IMPORTS** -> collections (Runtime module namespace reference)
- logging.StreamHandler - **INHERITS** -> logging.Handler (Runtime class __bases__)
- logging.StreamHandler - **DECLARES_METHOD** -> logging.StreamHandler.flush (Runtime class dictionary)
- logging.StreamHandler - **DECLARES_METHOD** -> logging.StreamHandler.emit (Runtime class dictionary)
- logging.NullHandler - **INHERITS** -> logging.Handler (Runtime class __bases__)
- logging.NullHandler - **DECLARES_METHOD** -> logging.NullHandler.createLock (Runtime class dictionary)
- logging.NullHandler - **DECLARES_METHOD** -> logging.NullHandler.handle (Runtime class dictionary)
- logging.NullHandler - **DECLARES_METHOD** -> logging.NullHandler.emit (Runtime class dictionary)
- logging.LoggerAdapter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- logging.LoggerAdapter - **DECLARES_METHOD** -> logging.LoggerAdapter.info (Runtime class dictionary)
- logging.LoggerAdapter - **DECLARES_METHOD** -> logging.LoggerAdapter.log (Runtime class dictionary)
- logging.LoggerAdapter - **DECLARES_METHOD** -> logging.LoggerAdapter.process (Runtime class dictionary)
- logging.LoggerAdapter - **DECLARES_METHOD** -> logging.LoggerAdapter.exception (Runtime class dictionary)
- logging.LoggerAdapter - **DECLARES_METHOD** -> logging.LoggerAdapter.isEnabledFor (Runtime class dictionary)
- logging.LoggerAdapter - **DECLARES_METHOD** -> logging.LoggerAdapter.warning (Runtime class dictionary)
- logging.LoggerAdapter - **DECLARES_METHOD** -> logging.LoggerAdapter.critical (Runtime class dictionary)
- logging.LoggerAdapter - **DECLARES_METHOD** -> logging.LoggerAdapter.error (Runtime class dictionary)
- logging.LoggerAdapter - **DECLARES_METHOD** -> logging.LoggerAdapter.debug (Runtime class dictionary)
- logging - **IMPORTS** -> warnings (Runtime module namespace reference)
- logging - **IMPORTS** -> time (Runtime module namespace reference)
- logging - **IMPORTS** -> sys (Runtime module namespace reference)
- logging - **IMPORTS** -> logging.config (Runtime module namespace reference)
- logging.PlaceHolder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- logging.PlaceHolder - **DECLARES_METHOD** -> logging.PlaceHolder.append (Runtime class dictionary)
- logging - **EXPOSES_RUNTIME_INSTANCE** -> logging.Formatter (Instance found in module global namespace)
- logging.BufferingFormatter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- logging.BufferingFormatter - **DECLARES_METHOD** -> logging.BufferingFormatter.formatFooter (Runtime class dictionary)
- logging.BufferingFormatter - **DECLARES_METHOD** -> logging.BufferingFormatter.format (Runtime class dictionary)
- logging.BufferingFormatter - **DECLARES_METHOD** -> logging.BufferingFormatter.formatHeader (Runtime class dictionary)
- logging - **IMPORTS** -> thread (Runtime module namespace reference)
- logging - **IMPORTS** -> atexit (Runtime module namespace reference)
- logging - **EXPOSES_RUNTIME_INSTANCE** -> logging.RootLogger (Instance found in module global namespace)
- logging - **IMPORTS** -> traceback (Runtime module namespace reference)
- logging - **IMPORTS** -> weakref (Runtime module namespace reference)
- logging - **IMPORTS** -> threading (Runtime module namespace reference)
- logging - **IMPORTS** -> os (Runtime module namespace reference)
- logging.RootLogger - **INHERITS** -> logging.Logger (Runtime class __bases__)