# shared_utils

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/shared_utils
- **Objects:** 61
- **Updated:** 2026-12-02 11:22:43

## Objects

### shared_utils

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client_common/shared_utils/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "AlwaysValidObject", 
    "BigWorld", 
    "BitmaskHelper", 
    "BoundMethodWeakref", 
    "CONST_CONTAINER", 
    "IS_EDITOR", 
    "IntegralTypes", 
    "LOG_CURRENT_EXCEPTION", 
    "ScalarTypes", 
    "_INT64_SET_BITS_INDEXES_MAP", 
    "_getBitIndexesMap", 
    "_logger", 
    "absolute_import", 
    "account_helpers", 
    "adisp_async", 
    "allEqual", 
    "avatar_helpers", 
    "awaitNextFrame", 
    "basestring", 
    "collapseIntervals", 
    "decimal_round", 
    "filter", 
    "findFirst", 
    "first", 
    "forEach", 
    "getSafeFromCollection", 
    "inPercents", 
    "isDefaultDict", 
    "isEmpty", 
    "itertools", 
    "logging", 
    "long", 
    "makeTupleByDict", 
    "nextTick", 
    "notImplementedCall", 
    "partial", 
    "prettyPrint", 
    "safeCall", 
    "safeCancelCallback", 
    "safeExecute", 
    "safeForEach", 
    "safeIndexOf", 
    "skipInEditor", 
    "time", 
    "timeit", 
    "typing", 
    "updateDict", 
    "vehicle_utils", 
    "viewitems", 
    "weakref", 
    "wraps"
  ]
}

### shared_utils.AlwaysValidObject

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_makeName", 
    "getName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### shared_utils.AlwaysValidObject._makeName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, parentName, nodeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.AlwaysValidObject"
}

### shared_utils.AlwaysValidObject.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.AlwaysValidObject"
}

### shared_utils.BitmaskHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "add", 
    "addIfNot", 
    "getSetBitIndexes", 
    "getSetBitsCount", 
    "hasAllBitsSet", 
    "hasAnyBitSet", 
    "isBitSet", 
    "iterateInt64SetBitsIndexes", 
    "iterateSetBitsIndexes", 
    "remove", 
    "removeIfHas"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### shared_utils.BitmaskHelper.add

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.BitmaskHelper"
}

### shared_utils.BitmaskHelper.addIfNot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.BitmaskHelper"
}

### shared_utils.BitmaskHelper.getSetBitIndexes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.BitmaskHelper"
}

### shared_utils.BitmaskHelper.getSetBitsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.BitmaskHelper"
}

### shared_utils.BitmaskHelper.hasAllBitsSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number, mask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.BitmaskHelper"
}

### shared_utils.BitmaskHelper.hasAnyBitSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number, mask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.BitmaskHelper"
}

### shared_utils.BitmaskHelper.isBitSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number, bitIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.BitmaskHelper"
}

### shared_utils.BitmaskHelper.iterateInt64SetBitsIndexes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.BitmaskHelper"
}

### shared_utils.BitmaskHelper.iterateSetBitsIndexes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.BitmaskHelper"
}

### shared_utils.BitmaskHelper.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.BitmaskHelper"
}

### shared_utils.BitmaskHelper.removeIfHas

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.BitmaskHelper"
}

### shared_utils.BoundMethodWeakref

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### shared_utils.CONST_CONTAINER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### shared_utils.CONST_CONTAINER.ALL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.CONST_CONTAINER"
}

### shared_utils.CONST_CONTAINER._CONST_CONTAINER__doInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.CONST_CONTAINER"
}

### shared_utils.CONST_CONTAINER.getIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.CONST_CONTAINER"
}

### shared_utils.CONST_CONTAINER.getKeyByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.CONST_CONTAINER"
}

### shared_utils.CONST_CONTAINER.hasKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.CONST_CONTAINER"
}

### shared_utils.CONST_CONTAINER.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.CONST_CONTAINER"
}

### shared_utils.IS_EDITOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### shared_utils.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### shared_utils._getBitIndexesMap

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (capacity)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### shared_utils._logger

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

### shared_utils.adisp_async

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication

### shared_utils.allEqual

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### shared_utils.awaitNextFrame

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### shared_utils.basestring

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

### shared_utils.collapseIntervals

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (sequence)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### shared_utils.decimal_round

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### shared_utils.filter

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ifilter(function or None, sequence) --> ifilter object

Return those items of sequence for which function(item) is true.
If function is None, return the items that are true.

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

### shared_utils.filter.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.filter"
}

### shared_utils.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### shared_utils.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### shared_utils.forEach

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (function, sequence)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### shared_utils.getSafeFromCollection

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### shared_utils.inPercents

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### shared_utils.isDefaultDict

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (sourceDict, defaultDict)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### shared_utils.isEmpty

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (sequence)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### shared_utils.long

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

long(x=0) -> long
long(x, base=10) -> long

Convert a number or string to a long integer, or return 0L if no arguments
are given.  If x is floating point, the conversion truncates towards zero.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4L

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
  "attribute_names": [
    "bit_length", 
    "conjugate", 
    "denominator", 
    "imag", 
    "numerator", 
    "real"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Localization and Text

### shared_utils.long.bit_length

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

long.bit_length() -> int or long

Number of bits necessary to represent self in binary.
>>> bin(37L)
'0b100101'
>>> (37L).bit_length()
6

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.long"
}

### shared_utils.long.conjugate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Returns self, the complex conjugate of any long.

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.long"
}

### shared_utils.makeTupleByDict

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (ntClass, data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### shared_utils.nextTick

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Timers and Scheduling

### shared_utils.notImplementedCall

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication

### shared_utils.partial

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

### shared_utils.prettyPrint

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### shared_utils.safeCall

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (function, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication

### shared_utils.safeCancelCallback

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (callbackID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### shared_utils.safeExecute

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (function)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### shared_utils.safeForEach

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (function, sequence)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### shared_utils.safeIndexOf

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### shared_utils.skipInEditor

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (method)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### shared_utils.timeit

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (method)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### shared_utils.updateDict

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (sourceDict, diffDict)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### shared_utils.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### shared_utils.wraps

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- shared_utils.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- shared_utils.BitmaskHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- shared_utils.BitmaskHelper - **DECLARES_METHOD** -> shared_utils.BitmaskHelper.getSetBitIndexes (Runtime class dictionary)
- shared_utils.BitmaskHelper - **DECLARES_METHOD** -> shared_utils.BitmaskHelper.getSetBitsCount (Runtime class dictionary)
- shared_utils.BitmaskHelper - **DECLARES_METHOD** -> shared_utils.BitmaskHelper.hasAllBitsSet (Runtime class dictionary)
- shared_utils.BitmaskHelper - **DECLARES_METHOD** -> shared_utils.BitmaskHelper.iterateInt64SetBitsIndexes (Runtime class dictionary)
- shared_utils.BitmaskHelper - **DECLARES_METHOD** -> shared_utils.BitmaskHelper.remove (Runtime class dictionary)
- shared_utils.BitmaskHelper - **DECLARES_METHOD** -> shared_utils.BitmaskHelper.add (Runtime class dictionary)
- shared_utils.BitmaskHelper - **DECLARES_METHOD** -> shared_utils.BitmaskHelper.isBitSet (Runtime class dictionary)
- shared_utils.BitmaskHelper - **DECLARES_METHOD** -> shared_utils.BitmaskHelper.removeIfHas (Runtime class dictionary)
- shared_utils.BitmaskHelper - **DECLARES_METHOD** -> shared_utils.BitmaskHelper.hasAnyBitSet (Runtime class dictionary)
- shared_utils.BitmaskHelper - **DECLARES_METHOD** -> shared_utils.BitmaskHelper.addIfNot (Runtime class dictionary)
- shared_utils.BitmaskHelper - **DECLARES_METHOD** -> shared_utils.BitmaskHelper.iterateSetBitsIndexes (Runtime class dictionary)
- shared_utils.filter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- shared_utils.filter - **DECLARES_METHOD** -> shared_utils.filter.next (Runtime class dictionary)
- shared_utils.basestring - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- shared_utils.long - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- shared_utils.long - **DECLARES_METHOD** -> shared_utils.long.conjugate (Runtime class dictionary)
- shared_utils.long - **DECLARES_METHOD** -> shared_utils.long.bit_length (Runtime class dictionary)
- shared_utils.AlwaysValidObject - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- shared_utils.AlwaysValidObject - **DECLARES_METHOD** -> shared_utils.AlwaysValidObject._makeName (Runtime class dictionary)
- shared_utils.AlwaysValidObject - **DECLARES_METHOD** -> shared_utils.AlwaysValidObject.getName (Runtime class dictionary)
- shared_utils - **IMPORTS** -> typing (Runtime module namespace reference)
- shared_utils - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- shared_utils - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- shared_utils - **IMPORTS** -> shared_utils.avatar_helpers (Runtime module namespace reference)
- shared_utils - **IMPORTS** -> shared_utils.vehicle_utils (Runtime module namespace reference)
- shared_utils.BoundMethodWeakref - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- shared_utils - **IMPORTS** -> logging (Runtime module namespace reference)
- shared_utils.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- shared_utils.CONST_CONTAINER - **DECLARES_METHOD** -> shared_utils.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- shared_utils.CONST_CONTAINER - **DECLARES_METHOD** -> shared_utils.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- shared_utils.CONST_CONTAINER - **DECLARES_METHOD** -> shared_utils.CONST_CONTAINER.getIterator (Runtime class dictionary)
- shared_utils.CONST_CONTAINER - **DECLARES_METHOD** -> shared_utils.CONST_CONTAINER.hasValue (Runtime class dictionary)
- shared_utils.CONST_CONTAINER - **DECLARES_METHOD** -> shared_utils.CONST_CONTAINER.ALL (Runtime class dictionary)
- shared_utils.CONST_CONTAINER - **DECLARES_METHOD** -> shared_utils.CONST_CONTAINER.hasKey (Runtime class dictionary)
- shared_utils - **IMPORTS** -> shared_utils.account_helpers (Runtime module namespace reference)
- shared_utils - **IMPORTS** -> weakref (Runtime module namespace reference)
- shared_utils - **IMPORTS** -> itertools (Runtime module namespace reference)
- shared_utils - **IMPORTS** -> time (Runtime module namespace reference)