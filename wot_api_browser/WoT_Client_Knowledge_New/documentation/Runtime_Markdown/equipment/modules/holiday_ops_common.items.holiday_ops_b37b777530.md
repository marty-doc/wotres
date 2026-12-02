# holiday_ops_common.items.holiday_ops

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/holiday_ops_common.items.holiday_ops
- **Objects:** 41
- **Updated:** 2026-12-02 11:19:59

## Objects

### holiday_ops_common.items.holiday_ops

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/common/holiday_ops_common/items/holiday_ops.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "COLLECTION_SLOTS_XML_PATH", 
    "Dict", 
    "HOSoftException", 
    "IS_BASEAPP", 
    "LEVEL_REWARD_ID_TEMPLATE", 
    "LOG_CURRENT_EXCEPTION", 
    "List", 
    "MAX_ATMOSPHERE_LVL", 
    "MIN_ATMOSPHERE_LVL", 
    "Optional", 
    "SACK_OWNER_TOY_TYPES", 
    "TOY_OBJECTS_IDS_BY_NAME", 
    "TOY_TYPES_BY_OBJECT", 
    "TOY_TYPE_IDS_BY_NAME", 
    "TOY_USUAL_TYPES", 
    "TYPE_CHECKING", 
    "VARIADIC_DISCOUNTS_XML_PATH", 
    "YEARS_INFO", 
    "_buildToyGroups", 
    "_calculateExpectedCount", 
    "_findMissingToys", 
    "absolute_import", 
    "buildVariadicDiscountsCache", 
    "collectibles", 
    "dictlike", 
    "g_cache", 
    "getObjectByToyType", 
    "getToyGroupID", 
    "getToyMask", 
    "getToyObjectID", 
    "init", 
    "readSlots", 
    "singleton", 
    "viewitems", 
    "viewvalues"
  ]
}

### holiday_ops_common.items.holiday_ops.COLLECTION_SLOTS_XML_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/item_defs/ho27/slots.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** File System and Packages

### holiday_ops_common.items.holiday_ops.Dict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

### holiday_ops_common.items.holiday_ops.Dict._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.items.holiday_ops.Dict"
}

### holiday_ops_common.items.holiday_ops.HOSoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

**Additional Topics:** Logging and Diagnostics

### holiday_ops_common.items.holiday_ops.IS_BASEAPP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** BigWorld Engine

### holiday_ops_common.items.holiday_ops.LEVEL_REWARD_ID_TEMPLATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ho:level:{}

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Progression and Economy

### holiday_ops_common.items.holiday_ops.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### holiday_ops_common.items.holiday_ops.List

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

### holiday_ops_common.items.holiday_ops.List._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.items.holiday_ops.List"
}

### holiday_ops_common.items.holiday_ops.MAX_ATMOSPHERE_LVL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### holiday_ops_common.items.holiday_ops.MIN_ATMOSPHERE_LVL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### holiday_ops_common.items.holiday_ops.Optional

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### holiday_ops_common.items.holiday_ops.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### holiday_ops_common.items.holiday_ops.VARIADIC_DISCOUNTS_XML_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/item_defs/ho27/variadic_discounts.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** File System and Packages

### holiday_ops_common.items.holiday_ops.YEARS_INFO

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "CURRENT_YEAR", 
    "CURRENT_YEAR_STR", 
    "FIRST_YEAR", 
    "YearType", 
    "_COLLECTION_KEY_BY_YEAR", 
    "_TOY_COLLECTION_BYTES_BY_YEAR", 
    "_TOY_COLLECTION_OFFSETS", 
    "_checkCorrectYearNum", 
    "_initToyCollectionOffsets", 
    "allYearsDecreasingIter", 
    "archiveYearsDecreasingIter", 
    "convertYearToNum", 
    "getCollectionKeyForYear", 
    "getToyCollectionBytesForYear", 
    "getToyCollectionMaxToyID", 
    "getToyCollectionOffsetForYear"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops_common.items.holiday_ops.YEARS_INFO.YearType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.items.holiday_ops.YEARS_INFO"
}

### holiday_ops_common.items.holiday_ops.YEARS_INFO._checkCorrectYearNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (year)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.items.holiday_ops.YEARS_INFO"
}

### holiday_ops_common.items.holiday_ops.YEARS_INFO._initToyCollectionOffsets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.items.holiday_ops.YEARS_INFO"
}

### holiday_ops_common.items.holiday_ops.YEARS_INFO.allYearsDecreasingIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.items.holiday_ops.YEARS_INFO"
}

### holiday_ops_common.items.holiday_ops.YEARS_INFO.archiveYearsDecreasingIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.items.holiday_ops.YEARS_INFO"
}

**Additional Topics:** File System and Packages

### holiday_ops_common.items.holiday_ops.YEARS_INFO.convertYearToNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (year)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.items.holiday_ops.YEARS_INFO"
}

### holiday_ops_common.items.holiday_ops.YEARS_INFO.getCollectionKeyForYear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (year)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.items.holiday_ops.YEARS_INFO"
}

### holiday_ops_common.items.holiday_ops.YEARS_INFO.getToyCollectionBytesForYear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (year)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.items.holiday_ops.YEARS_INFO"
}

### holiday_ops_common.items.holiday_ops.YEARS_INFO.getToyCollectionMaxToyID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, year)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.items.holiday_ops.YEARS_INFO"
}

### holiday_ops_common.items.holiday_ops.YEARS_INFO.getToyCollectionOffsetForYear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (year)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.items.holiday_ops.YEARS_INFO"
}

### holiday_ops_common.items.holiday_ops._buildToyGroups

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (toysDescriptors)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### holiday_ops_common.items.holiday_ops._calculateExpectedCount

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (toysInfos)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### holiday_ops_common.items.holiday_ops._findMissingToys

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (toysInfos, obtainedGroups)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### holiday_ops_common.items.holiday_ops.buildVariadicDiscountsCache

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlPath)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### holiday_ops_common.items.holiday_ops.dictlike

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (f)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### holiday_ops_common.items.holiday_ops.g_cache

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_g_cache__cfg", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "holiday_ops_common.items.holiday_ops.g_cache"
}

### holiday_ops_common.items.holiday_ops.getObjectByToyType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (toyType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### holiday_ops_common.items.holiday_ops.getToyGroupID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (typeID=, toyDescr=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### holiday_ops_common.items.holiday_ops.getToyMask

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (toyID, year)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### holiday_ops_common.items.holiday_ops.getToyObjectID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (toyID=, toyDescr=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### holiday_ops_common.items.holiday_ops.init

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (nofail=True)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### holiday_ops_common.items.holiday_ops.readSlots

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xmlPath)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### holiday_ops_common.items.holiday_ops.singleton

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### holiday_ops_common.items.holiday_ops.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### holiday_ops_common.items.holiday_ops.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- holiday_ops_common.items.holiday_ops.List - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- holiday_ops_common.items.holiday_ops.List - **INHERITS** -> typing.MutableSequence (Runtime class __bases__)
- holiday_ops_common.items.holiday_ops.List - **DECLARES_METHOD** -> holiday_ops_common.items.holiday_ops.List._gorg (Runtime class dictionary)
- holiday_ops_common.items.holiday_ops.Dict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- holiday_ops_common.items.holiday_ops.Dict - **INHERITS** -> typing.MutableMapping (Runtime class __bases__)
- holiday_ops_common.items.holiday_ops.Dict - **DECLARES_METHOD** -> holiday_ops_common.items.holiday_ops.Dict._gorg (Runtime class dictionary)
- holiday_ops_common.items.holiday_ops.HOSoftException - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- holiday_ops_common.items.holiday_ops - **IMPORTS** -> holiday_ops_common.items.collectibles (Runtime module namespace reference)
- holiday_ops_common.items.holiday_ops - **EXPOSES_RUNTIME_INSTANCE** -> holiday_ops_common.items.holiday_ops.g_cache (Instance found in module global namespace)
- holiday_ops_common.items.holiday_ops.YEARS_INFO - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops_common.items.holiday_ops.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops_common.items.holiday_ops.YEARS_INFO.archiveYearsDecreasingIter (Runtime class dictionary)
- holiday_ops_common.items.holiday_ops.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops_common.items.holiday_ops.YEARS_INFO._checkCorrectYearNum (Runtime class dictionary)
- holiday_ops_common.items.holiday_ops.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops_common.items.holiday_ops.YEARS_INFO.getCollectionKeyForYear (Runtime class dictionary)
- holiday_ops_common.items.holiday_ops.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops_common.items.holiday_ops.YEARS_INFO.allYearsDecreasingIter (Runtime class dictionary)
- holiday_ops_common.items.holiday_ops.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops_common.items.holiday_ops.YEARS_INFO.YearType (Runtime class dictionary)
- holiday_ops_common.items.holiday_ops.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops_common.items.holiday_ops.YEARS_INFO.getToyCollectionMaxToyID (Runtime class dictionary)
- holiday_ops_common.items.holiday_ops.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops_common.items.holiday_ops.YEARS_INFO.getToyCollectionOffsetForYear (Runtime class dictionary)
- holiday_ops_common.items.holiday_ops.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops_common.items.holiday_ops.YEARS_INFO.convertYearToNum (Runtime class dictionary)
- holiday_ops_common.items.holiday_ops.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops_common.items.holiday_ops.YEARS_INFO.getToyCollectionBytesForYear (Runtime class dictionary)
- holiday_ops_common.items.holiday_ops.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops_common.items.holiday_ops.YEARS_INFO._initToyCollectionOffsets (Runtime class dictionary)