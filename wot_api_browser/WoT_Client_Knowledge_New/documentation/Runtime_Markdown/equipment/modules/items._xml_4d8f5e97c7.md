# items._xml

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/items._xml
- **Objects:** 91
- **Updated:** 2026-12-02 11:20:03

## Objects

### items._xml

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/items/_xml.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 100, 
  "attribute_names": [
    "Any", 
    "Callable", 
    "Generator", 
    "IS_EDITOR", 
    "LOG_ERROR", 
    "ListRewriter", 
    "Optional", 
    "RentType", 
    "ResMgr", 
    "SEASON_TYPE_BY_NAME", 
    "SoftException", 
    "TYPE_CHECKING", 
    "_cacheValue", 
    "_g_floatTuples", 
    "_g_floats", 
    "_g_intTuples", 
    "absolute_import", 
    "cacheFloat", 
    "cacheFloatTuples", 
    "cacheIntTuples", 
    "cacheTuple", 
    "cachedFloat", 
    "clearCaches", 
    "collections", 
    "constants", 
    "deleteAndCleanup", 
    "getChildren", 
    "getChildrenWithContext", 
    "getItemsWithContext", 
    "getSubSectionWithContext", 
    "getSubsection", 
    "intern", 
    "iteritems", 
    "keyExists", 
    "keyMatches", 
    "listChildren", 
    "matchChild", 
    "matchChildren", 
    "partial", 
    "raiseWrongSeasonCycleID", 
    "raiseWrongSeasonID", 
    "raiseWrongSection", 
    "raiseWrongXml", 
    "readBool", 
    "readFloat", 
    "readFloatOrNone", 
    "readFraction", 
    "readIcon", 
    "readIconWithDefaultParams", 
    "readInt", 
    "readIntOrNone", 
    "readMatrix", 
    "readNonEmptyString", 
    "readNonNegativeFloat", 
    "readNonNegativeInt", 
    "readPositiveFloat", 
    "readPositiveInt", 
    "readPositiveVector2", 
    "readPostProgressionPrice", 
    "readPrice", 
    "readRentDays", 
    "readRentPrice", 
    "readRentSeason", 
    "readRentSeasonCycles", 
    "readString", 
    "readStringOrEmpty", 
    "readStringOrNone", 
    "readStringWithDefaultValue", 
    "readTupleOfBools", 
    "readTupleOfFloats", 
    "readTupleOfInts", 
    "readTupleOfNonNegativeFloats", 
    "readTupleOfNonNegativeInts", 
    "readTupleOfPositiveFloats", 
    "readTupleOfPositiveInts", 
    "readTupleOfStrings", 
    "readVector2", 
    "readVector3", 
    "readVector3OrNone", 
    "removeSameSection", 
    "rewriteBool", 
    "rewriteData", 
    "rewriteFloat", 
    "rewriteInt", 
    "rewriteMatrix", 
    "rewriteString", 
    "rewriteTupleOfFloats", 
    "rewriteTupleOfInts", 
    "rewriteVector2", 
    "rewriteVector3", 
    "rewriteVector4", 
    "tupleToString", 
    "type_traits", 
    "wraps"
  ]
}

### items._xml.Any

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items._xml.Callable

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

**Additional Topics:** Client-Server Communication, Python API and Object Model

### items._xml.Callable._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items._xml.Callable"
}

**Additional Topics:** Client-Server Communication, Python API and Object Model

### items._xml.Generator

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
    "typing.Iterator"
  ]
}

### items._xml.Generator._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items._xml.Generator"
}

### items._xml.IS_EDITOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### items._xml.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items._xml.ListRewriter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_ListRewriter__changed", 
    "_ListRewriter__path", 
    "_ListRewriter__section", 
    "_ListRewriter__sections", 
    "changed", 
    "flush", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items._xml.ListRewriter.changed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items._xml.ListRewriter"
}

### items._xml.ListRewriter.flush

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "items._xml.ListRewriter"
}

### items._xml.ListRewriter.next

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "items._xml.ListRewriter"
}

### items._xml.Optional

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items._xml.RentType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "BATTLES_RENT", 
    "NO_RENT", 
    "SEASON_CYCLE_RENT", 
    "SEASON_RENT", 
    "TELECOM_RENT", 
    "TIME_RENT", 
    "WINS_RENT", 
    "WOTPLUS_RENT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items._xml.SoftException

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

### items._xml.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### items._xml._cacheValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (f, storage)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items._xml.cacheFloat

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items._xml.cacheFloatTuples

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items._xml.cacheIntTuples

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items._xml.cacheTuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (f, valueStorage, tupleStorage)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items._xml.cachedFloat

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items._xml.clearCaches

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items._xml.deleteAndCleanup

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section, path)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items._xml.getChildren

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items._xml.getChildrenWithContext

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text

### items._xml.getItemsWithContext

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text

### items._xml.getSubSectionWithContext

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Localization and Text, Resources and Configuration, XML and Game Configuration

### items._xml.getSubsection

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### items._xml.intern

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

intern(string) -> string

``Intern'' the given string.  This enters the string in the (global)
table of interned strings whose purpose is to speed up dictionary lookups.
Return the string itself or the previously interned string object with the
same value.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Physics and Movement

### items._xml.iteritems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items._xml.keyExists

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section, key)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items._xml.keyMatches

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section, key, value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items._xml.listChildren

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section, path)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items._xml.matchChild

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section, path, predicate)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items._xml.matchChildren

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section, path, predicate)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items._xml.partial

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

### items._xml.raiseWrongSeasonCycleID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, rentPackageName, subsectionName, cycleID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items._xml.raiseWrongSeasonID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, rentPackageName, subsectionName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items._xml.raiseWrongSection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlContext, subsectionName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### items._xml.raiseWrongXml

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlContext, subsectionName, msg)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items._xml.readBool

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items._xml.readFloat

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items._xml.readFloatOrNone

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items._xml.readFraction

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items._xml.readIcon

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, subsectionName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items._xml.readIconWithDefaultParams

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items._xml.readInt

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items._xml.readIntOrNone

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, subsectionName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items._xml.readMatrix

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, subsectionName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items._xml.readNonEmptyString

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, subsectionName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items._xml.readNonNegativeFloat

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items._xml.readNonNegativeInt

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items._xml.readPositiveFloat

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items._xml.readPositiveInt

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, subsectionName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items._xml.readPositiveVector2

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, subsectionName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items._xml.readPostProgressionPrice

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, subsectionName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy

### items._xml.readPrice

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, subsectionName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items._xml.readRentDays

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, rentPrices, previousRentDays, section, subsectionName, rentPackageName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items._xml.readRentPrice

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, subsectionName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items._xml.readRentSeason

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, rentPrices, previousSeasonIDs, section, subsectionName, rentPackageName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items._xml.readRentSeasonCycles

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, subsectionName, defaultPrice, defaultCompensation, seasonType, packageName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items._xml.readString

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, subsectionName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items._xml.readStringOrEmpty

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, subsectionName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items._xml.readStringOrNone

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, subsectionName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items._xml.readStringWithDefaultValue

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items._xml.readTupleOfBools

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items._xml.readTupleOfFloats

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items._xml.readTupleOfInts

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items._xml.readTupleOfNonNegativeFloats

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items._xml.readTupleOfNonNegativeInts

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items._xml.readTupleOfPositiveFloats

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items._xml.readTupleOfPositiveInts

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items._xml.readTupleOfStrings

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items._xml.readVector2

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, subsectionName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items._xml.readVector3

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items._xml.readVector3OrNone

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlCtx, section, subsectionName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items._xml.removeSameSection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (sectionA, sectionB)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### items._xml.rewriteBool

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items._xml.rewriteData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items._xml.rewriteFloat

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items._xml.rewriteInt

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items._xml.rewriteMatrix

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items._xml.rewriteString

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items._xml.rewriteTupleOfFloats

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items._xml.rewriteTupleOfInts

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items._xml.rewriteVector2

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items._xml.rewriteVector3

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items._xml.rewriteVector4

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items._xml.tupleToString

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (values, writeFunSuffix)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### items._xml.wraps

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- items._xml.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items._xml - **IMPORTS** -> constants (Runtime module namespace reference)
- items._xml.Generator - **INHERITS** -> typing.Iterator (Runtime class __bases__)
- items._xml.Generator - **DECLARES_METHOD** -> items._xml.Generator._gorg (Runtime class dictionary)
- items._xml.Callable - **INHERITS** -> _abcoll.Callable (Runtime class __bases__)
- items._xml.Callable - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items._xml.Callable - **DECLARES_METHOD** -> items._xml.Callable._gorg (Runtime class dictionary)
- items._xml - **IMPORTS** -> items.type_traits (Runtime module namespace reference)
- items._xml - **IMPORTS** -> collections (Runtime module namespace reference)
- items._xml.ListRewriter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- items._xml.ListRewriter - **DECLARES_PROPERTY** -> items._xml.ListRewriter.changed (Runtime property descriptor)
- items._xml.ListRewriter - **DECLARES_METHOD** -> items._xml.ListRewriter.next (Runtime class dictionary)
- items._xml.ListRewriter - **DECLARES_METHOD** -> items._xml.ListRewriter.flush (Runtime class dictionary)
- items._xml.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- items._xml - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- items._xml.RentType - **INHERITS** -> __builtin__.object (Runtime class __bases__)