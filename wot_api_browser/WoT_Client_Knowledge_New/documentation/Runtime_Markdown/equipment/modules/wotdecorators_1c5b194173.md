# wotdecorators

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/wotdecorators
- **Objects:** 35
- **Updated:** 2026-12-02 11:23:50

## Objects

### wotdecorators

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/wotdecorators.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "Any", 
    "CLASS", 
    "CRITICAL_ERROR", 
    "Callable", 
    "Generic", 
    "IS_BASEAPP", 
    "IS_CELLAPP", 
    "IS_DEVELOPMENT", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_ERROR", 
    "LOG_TIME_WARNING", 
    "SERVER_TICK_LENGTH", 
    "SoftException", 
    "Type", 
    "TypeVar", 
    "_argsToLogID", 
    "_logErrorMessageFromArgs", 
    "absolute_import", 
    "condition", 
    "decorate", 
    "decorator", 
    "exposedtoclient", 
    "incrTickOverspends", 
    "inspect", 
    "limitExposedToClientCalls", 
    "logger", 
    "logging", 
    "noexcept", 
    "noexceptReturn", 
    "nofail", 
    "singleton", 
    "time", 
    "time_tracking", 
    "update_wrapper", 
    "wraps"
  ]
}

**Additional Topics:** Python API and Object Model

### wotdecorators.Any

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### wotdecorators.CLASS

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### wotdecorators.CRITICAL_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Damage and Destruction, Python API and Object Model

### wotdecorators.Callable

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

**Additional Topics:** Python API and Object Model, Client-Server Communication

### wotdecorators.Callable._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "wotdecorators.Callable"
}

**Additional Topics:** Python API and Object Model, Client-Server Communication

### wotdecorators.Generic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Python API and Object Model

### wotdecorators.Generic._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "wotdecorators.Generic"
}

**Additional Topics:** Python API and Object Model

### wotdecorators.IS_BASEAPP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** BigWorld Engine, Python API and Object Model

### wotdecorators.IS_CELLAPP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** BigWorld Engine, Python API and Object Model

### wotdecorators.IS_DEVELOPMENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Python API and Object Model

### wotdecorators.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics, Python API and Object Model

### wotdecorators.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### wotdecorators.LOG_TIME_WARNING

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics, Python API and Object Model

### wotdecorators.SERVER_TICK_LENGTH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Client-Server Communication, Python API and Object Model, Timers and Scheduling

### wotdecorators.SoftException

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

**Additional Topics:** Logging and Diagnostics, Python API and Object Model

### wotdecorators.Type

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "typing.Generic"
  ]
}

**Additional Topics:** Python API and Object Model

### wotdecorators.Type._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "wotdecorators.Type"
}

**Additional Topics:** Python API and Object Model

### wotdecorators.TypeVar

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_get_type_vars"
  ], 
  "bases": [
    "typing._TypingBase"
  ]
}

**Additional Topics:** Python API and Object Model

### wotdecorators.TypeVar._get_type_vars

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tvars)

**Attributes and Metadata (JSON):**

{
  "owner_class": "wotdecorators.TypeVar"
}

**Additional Topics:** Python API and Object Model

### wotdecorators._argsToLogID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### wotdecorators._logErrorMessageFromArgs

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (prefix, args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### wotdecorators.condition

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### wotdecorators.decorate

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func, dec)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### wotdecorators.decorator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dec)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### wotdecorators.exposedtoclient

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Python API and Object Model

### wotdecorators.incrTickOverspends

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model, Timers and Scheduling

### wotdecorators.limitExposedToClientCalls

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cooldown=0.09, periodLength=1.0, errorThreshold=1, storageAttr=__exposedCallsStorage__)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Python API and Object Model

### wotdecorators.logger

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

**Additional Topics:** Logging and Diagnostics, Python API and Object Model

### wotdecorators.noexcept

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### wotdecorators.noexceptReturn

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (returnOnExcept)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### wotdecorators.nofail

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### wotdecorators.singleton

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### wotdecorators.update_wrapper

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

### wotdecorators.wraps

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model

## Relationships

- wotdecorators.TypeVar - **INHERITS** -> typing._TypingBase (Runtime class __bases__)
- wotdecorators.TypeVar - **DECLARES_METHOD** -> wotdecorators.TypeVar._get_type_vars (Runtime class dictionary)
- wotdecorators.Generic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- wotdecorators.Generic - **DECLARES_METHOD** -> wotdecorators.Generic._gorg (Runtime class dictionary)
- wotdecorators - **IMPORTS** -> py2to3.backport.inspect (Runtime module namespace reference)
- wotdecorators.Type - **INHERITS** -> typing.Generic (Runtime class __bases__)
- wotdecorators.Type - **DECLARES_METHOD** -> wotdecorators.Type._gorg (Runtime class dictionary)
- wotdecorators.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- wotdecorators.Callable - **INHERITS** -> _abcoll.Callable (Runtime class __bases__)
- wotdecorators.Callable - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- wotdecorators.Callable - **DECLARES_METHOD** -> wotdecorators.Callable._gorg (Runtime class dictionary)
- wotdecorators - **IMPORTS** -> logging (Runtime module namespace reference)
- wotdecorators - **IMPORTS** -> time_tracking (Runtime module namespace reference)
- wotdecorators - **IMPORTS** -> time (Runtime module namespace reference)
- wotdecorators - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)