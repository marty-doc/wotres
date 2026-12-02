# goodies.Goodies

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/goodies.Goodies
- **Objects:** 53
- **Updated:** 2026-12-02 11:00:06

## Objects

### goodies.Goodies

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/goodies/Goodies.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "ACTION_REASON_ID", 
    "GOODIE_STATE", 
    "GoodieException", 
    "GoodieResource", 
    "GoodieTarget", 
    "Goodies", 
    "LOG_DEBUG_DEV", 
    "LOG_WARNING", 
    "MAX_ACTIVE_BOOSTERS", 
    "SoftException", 
    "TYPE_CHECKING", 
    "WeakMethod", 
    "_ActualGoodiesDict", 
    "absolute_import", 
    "collections", 
    "decrementExpirationsInOrder", 
    "mergeExpirationsInto", 
    "viewitems", 
    "viewvalues"
  ]
}

**Additional Topics:** Store and Purchases

### goodies.Goodies.ACTION_REASON_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "ACTIVATION", 
    "APPLYING", 
    "DEACTIVATION", 
    "END_OF_EFFECT", 
    "EXPIRATION_HAS_PASSED", 
    "EXTERNAL", 
    "GOODIE_DISABLED", 
    "GOODIE_ENABLED", 
    "UNKNOWN", 
    "USE_BY_HAS_PASSED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Store and Purchases

### goodies.Goodies.ACTION_REASON_ID._member_type_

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
  "owner_class": "goodies.Goodies.ACTION_REASON_ID"
}

**Additional Topics:** Localization and Text, Store and Purchases

### goodies.Goodies.GOODIE_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "ACTIVE", 
    "INACTIVE", 
    "USED"
  ], 
  "bases": []
}

**Additional Topics:** Store and Purchases

### goodies.Goodies.GoodieException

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

**Additional Topics:** Logging and Diagnostics, Store and Purchases

### goodies.Goodies.GoodieResource

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_value", 
    "iterate", 
    "provideCompatibleValueDescr", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration, Store and Purchases

### goodies.Goodies.GoodieResource.iterate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.Goodies.GoodieResource"
}

**Additional Topics:** Resources and Configuration, Store and Purchases

### goodies.Goodies.GoodieResource.provideCompatibleValueDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, actualVal, isPercent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.Goodies.GoodieResource"
}

**Additional Topics:** Resources and Configuration, Store and Purchases

### goodies.Goodies.GoodieResource.value

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "goodies.Goodies.GoodieResource"
}

**Additional Topics:** Resources and Configuration, Store and Purchases

### goodies.Goodies.GoodieTarget

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "limit", 
    "targetID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Store and Purchases

### goodies.Goodies.GoodieTarget.limit

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "goodies.Goodies.GoodieTarget"
}

**Additional Topics:** Store and Purchases

### goodies.Goodies.GoodieTarget.targetID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "goodies.Goodies.GoodieTarget"
}

**Additional Topics:** Store and Purchases

### goodies.Goodies.Goodies

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "_Goodies__append", 
    "_Goodies__checkDuplicateResources", 
    "_Goodies__decrement", 
    "_Goodies__erase", 
    "_Goodies__expire", 
    "_Goodies__getBestAvailableGoodie", 
    "_Goodies__removeCallback", 
    "_Goodies__show", 
    "_Goodies__updateActual", 
    "_Goodies__updateCallback", 
    "activate", 
    "activeGoodiesCount", 
    "activeIds", 
    "actual", 
    "actualIds", 
    "apply", 
    "deactivateAll", 
    "erase", 
    "evaluate", 
    "expire", 
    "extend", 
    "getFirstGoodie", 
    "isGoodieEnabled", 
    "load", 
    "remove", 
    "test"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Store and Purchases

### goodies.Goodies.Goodies._Goodies__append

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.Goodies.Goodies"
}

**Additional Topics:** Store and Purchases

### goodies.Goodies.Goodies._Goodies__checkDuplicateResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, allResourcesByType, affectedResource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.Goodies.Goodies"
}

**Additional Topics:** Resources and Configuration, Store and Purchases

### goodies.Goodies.Goodies._Goodies__decrement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieID, amount, reasonID, skipActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.Goodies.Goodies"
}

**Additional Topics:** Store and Purchases

### goodies.Goodies.Goodies._Goodies__erase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieID, reasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.Goodies.Goodies"
}

**Additional Topics:** Store and Purchases

### goodies.Goodies.Goodies._Goodies__expire

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.Goodies.Goodies"
}

**Additional Topics:** Store and Purchases

### goodies.Goodies.Goodies._Goodies__getBestAvailableGoodie

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, target, resource, applyToZero)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.Goodies.Goodies"
}

**Additional Topics:** Store and Purchases

### goodies.Goodies.Goodies._Goodies__removeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieID, reasonID, amountDelta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.Goodies.Goodies"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Store and Purchases

### goodies.Goodies.Goodies._Goodies__show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, target, resources, returnDeltas, applyToZero)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.Goodies.Goodies"
}

**Additional Topics:** Store and Purchases

### goodies.Goodies.Goodies._Goodies__updateActual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieDefinition, newState, newFinishTime, newCounter, newExpirations, reasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.Goodies.Goodies"
}

**Additional Topics:** Store and Purchases

### goodies.Goodies.Goodies._Goodies__updateCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodie, reasonID, amountDelta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.Goodies.Goodies"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Store and Purchases

### goodies.Goodies.Goodies.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.Goodies.Goodies"
}

**Additional Topics:** Store and Purchases

### goodies.Goodies.Goodies.activeGoodiesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.Goodies.Goodies"
}

**Additional Topics:** Store and Purchases

### goodies.Goodies.Goodies.activeIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.Goodies.Goodies"
}

**Additional Topics:** Store and Purchases

### goodies.Goodies.Goodies.actual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.Goodies.Goodies"
}

**Additional Topics:** Store and Purchases

### goodies.Goodies.Goodies.actualIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.Goodies.Goodies"
}

**Additional Topics:** Store and Purchases

### goodies.Goodies.Goodies.apply

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.Goodies.Goodies"
}

**Additional Topics:** Store and Purchases

### goodies.Goodies.Goodies.deactivateAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.Goodies.Goodies"
}

**Additional Topics:** Store and Purchases

### goodies.Goodies.Goodies.erase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.Goodies.Goodies"
}

**Additional Topics:** Store and Purchases

### goodies.Goodies.Goodies.evaluate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.Goodies.Goodies"
}

**Additional Topics:** Store and Purchases

### goodies.Goodies.Goodies.expire

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.Goodies.Goodies"
}

**Additional Topics:** Store and Purchases

### goodies.Goodies.Goodies.extend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieID, state, counter, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.Goodies.Goodies"
}

**Additional Topics:** Store and Purchases

### goodies.Goodies.Goodies.getFirstGoodie

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, target, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.Goodies.Goodies"
}

**Additional Topics:** Store and Purchases

### goodies.Goodies.Goodies.isGoodieEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, target, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.Goodies.Goodies"
}

**Additional Topics:** Store and Purchases

### goodies.Goodies.Goodies.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieID, state, finishTime, counter, expirations)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.Goodies.Goodies"
}

**Additional Topics:** Store and Purchases

### goodies.Goodies.Goodies.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieID, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.Goodies.Goodies"
}

**Additional Topics:** Store and Purchases

### goodies.Goodies.Goodies.test

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.Goodies.Goodies"
}

**Additional Topics:** Store and Purchases

### goodies.Goodies.LOG_DEBUG_DEV

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics, Store and Purchases

### goodies.Goodies.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics, Store and Purchases

### goodies.Goodies.MAX_ACTIVE_BOOSTERS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

4

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Store and Purchases

### goodies.Goodies.SoftException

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

**Additional Topics:** Logging and Diagnostics, Store and Purchases

### goodies.Goodies.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Store and Purchases

### goodies.Goodies.WeakMethod

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_alive", 
    "_func_ref", 
    "_meth_type"
  ], 
  "bases": [
    "__builtin__.weakref"
  ]
}

**Additional Topics:** Store and Purchases

### goodies.Goodies._ActualGoodiesDict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_ActualGoodiesDict__getResource", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "checkResource", 
    "compareByResource"
  ], 
  "bases": [
    "_abcoll.MutableMapping", 
    "__builtin__.dict"
  ]
}

**Additional Topics:** Store and Purchases

### goodies.Goodies._ActualGoodiesDict._ActualGoodiesDict__getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.Goodies._ActualGoodiesDict"
}

**Additional Topics:** Resources and Configuration, Store and Purchases

### goodies.Goodies._ActualGoodiesDict.checkResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.Goodies._ActualGoodiesDict"
}

**Additional Topics:** Resources and Configuration, Store and Purchases

### goodies.Goodies._ActualGoodiesDict.compareByResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieID, anotherGoodieID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "goodies.Goodies._ActualGoodiesDict"
}

**Additional Topics:** Resources and Configuration, Store and Purchases

### goodies.Goodies.decrementExpirationsInOrder

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (amountToRemove, oldExpirations)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases

### goodies.Goodies.mergeExpirationsInto

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (source, target)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases

### goodies.Goodies.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Store and Purchases

### goodies.Goodies.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Store and Purchases

## Relationships

- goodies.Goodies.ACTION_REASON_ID - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- goodies.Goodies.ACTION_REASON_ID - **DECLARES_METHOD** -> goodies.Goodies.ACTION_REASON_ID._member_type_ (Runtime class dictionary)
- goodies.Goodies.GoodieResource - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- goodies.Goodies.GoodieResource - **DECLARES_METHOD** -> goodies.Goodies.GoodieResource.provideCompatibleValueDescr (Runtime class dictionary)
- goodies.Goodies.GoodieResource - **DECLARES_PROPERTY** -> goodies.Goodies.GoodieResource.value (Runtime property descriptor)
- goodies.Goodies.GoodieResource - **DECLARES_METHOD** -> goodies.Goodies.GoodieResource.iterate (Runtime class dictionary)
- goodies.Goodies._ActualGoodiesDict - **INHERITS** -> _abcoll.MutableMapping (Runtime class __bases__)
- goodies.Goodies._ActualGoodiesDict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- goodies.Goodies._ActualGoodiesDict - **DECLARES_METHOD** -> goodies.Goodies._ActualGoodiesDict._ActualGoodiesDict__getResource (Runtime class dictionary)
- goodies.Goodies._ActualGoodiesDict - **DECLARES_METHOD** -> goodies.Goodies._ActualGoodiesDict.compareByResource (Runtime class dictionary)
- goodies.Goodies._ActualGoodiesDict - **DECLARES_METHOD** -> goodies.Goodies._ActualGoodiesDict.checkResource (Runtime class dictionary)
- goodies.Goodies - **IMPORTS** -> collections (Runtime module namespace reference)
- goodies.Goodies.GoodieTarget - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- goodies.Goodies.GoodieTarget - **DECLARES_PROPERTY** -> goodies.Goodies.GoodieTarget.limit (Runtime property descriptor)
- goodies.Goodies.GoodieTarget - **DECLARES_PROPERTY** -> goodies.Goodies.GoodieTarget.targetID (Runtime property descriptor)
- goodies.Goodies.WeakMethod - **INHERITS** -> __builtin__.weakref (Runtime class __bases__)
- goodies.Goodies.Goodies - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- goodies.Goodies.Goodies - **DECLARES_METHOD** -> goodies.Goodies.Goodies.load (Runtime class dictionary)
- goodies.Goodies.Goodies - **DECLARES_METHOD** -> goodies.Goodies.Goodies.actualIds (Runtime class dictionary)
- goodies.Goodies.Goodies - **DECLARES_METHOD** -> goodies.Goodies.Goodies.activate (Runtime class dictionary)
- goodies.Goodies.Goodies - **DECLARES_METHOD** -> goodies.Goodies.Goodies.extend (Runtime class dictionary)
- goodies.Goodies.Goodies - **DECLARES_METHOD** -> goodies.Goodies.Goodies._Goodies__getBestAvailableGoodie (Runtime class dictionary)
- goodies.Goodies.Goodies - **DECLARES_METHOD** -> goodies.Goodies.Goodies.evaluate (Runtime class dictionary)
- goodies.Goodies.Goodies - **DECLARES_METHOD** -> goodies.Goodies.Goodies._Goodies__checkDuplicateResources (Runtime class dictionary)
- goodies.Goodies.Goodies - **DECLARES_METHOD** -> goodies.Goodies.Goodies._Goodies__expire (Runtime class dictionary)
- goodies.Goodies.Goodies - **DECLARES_METHOD** -> goodies.Goodies.Goodies.expire (Runtime class dictionary)
- goodies.Goodies.Goodies - **DECLARES_METHOD** -> goodies.Goodies.Goodies._Goodies__erase (Runtime class dictionary)
- goodies.Goodies.Goodies - **DECLARES_METHOD** -> goodies.Goodies.Goodies.apply (Runtime class dictionary)
- goodies.Goodies.Goodies - **DECLARES_METHOD** -> goodies.Goodies.Goodies.isGoodieEnabled (Runtime class dictionary)
- goodies.Goodies.Goodies - **DECLARES_METHOD** -> goodies.Goodies.Goodies._Goodies__decrement (Runtime class dictionary)
- goodies.Goodies.Goodies - **DECLARES_METHOD** -> goodies.Goodies.Goodies.actual (Runtime class dictionary)
- goodies.Goodies.Goodies - **DECLARES_METHOD** -> goodies.Goodies.Goodies.activeGoodiesCount (Runtime class dictionary)
- goodies.Goodies.Goodies - **DECLARES_METHOD** -> goodies.Goodies.Goodies._Goodies__removeCallback (Runtime class dictionary)
- goodies.Goodies.Goodies - **DECLARES_METHOD** -> goodies.Goodies.Goodies._Goodies__updateCallback (Runtime class dictionary)
- goodies.Goodies.Goodies - **DECLARES_METHOD** -> goodies.Goodies.Goodies.deactivateAll (Runtime class dictionary)
- goodies.Goodies.Goodies - **DECLARES_METHOD** -> goodies.Goodies.Goodies._Goodies__updateActual (Runtime class dictionary)
- goodies.Goodies.Goodies - **DECLARES_METHOD** -> goodies.Goodies.Goodies.activeIds (Runtime class dictionary)
- goodies.Goodies.Goodies - **DECLARES_METHOD** -> goodies.Goodies.Goodies.remove (Runtime class dictionary)
- goodies.Goodies.Goodies - **DECLARES_METHOD** -> goodies.Goodies.Goodies._Goodies__append (Runtime class dictionary)
- goodies.Goodies.Goodies - **DECLARES_METHOD** -> goodies.Goodies.Goodies.erase (Runtime class dictionary)
- goodies.Goodies.Goodies - **DECLARES_METHOD** -> goodies.Goodies.Goodies.test (Runtime class dictionary)
- goodies.Goodies.Goodies - **DECLARES_METHOD** -> goodies.Goodies.Goodies.getFirstGoodie (Runtime class dictionary)
- goodies.Goodies.Goodies - **DECLARES_METHOD** -> goodies.Goodies.Goodies._Goodies__show (Runtime class dictionary)
- goodies.Goodies.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- goodies.Goodies.GoodieException - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)