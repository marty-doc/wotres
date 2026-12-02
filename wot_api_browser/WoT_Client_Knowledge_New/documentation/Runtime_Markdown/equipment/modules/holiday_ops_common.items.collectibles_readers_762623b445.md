# holiday_ops_common.items.collectibles_readers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/holiday_ops_common.items.collectibles_readers
- **Objects:** 19
- **Updated:** 2026-12-02 11:19:58

## Objects

### holiday_ops_common.items.collectibles_readers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/common/holiday_ops_common/items/collectibles_readers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "BigWorld", 
    "HOSoftException", 
    "ToyDropSources", 
    "YEARS_INFO", 
    "_readCollection", 
    "_readCollections", 
    "_readToy", 
    "_readToys", 
    "absolute_import", 
    "intern"
  ]
}

### holiday_ops_common.items.collectibles_readers.HOSoftException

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

### holiday_ops_common.items.collectibles_readers.ToyDropSources

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ADVENT_CALENDAR", 
    "ALL", 
    "BIG_BOXES", 
    "CUSTOMIZATION_OBJECTS", 
    "GUEST", 
    "SACK_OWNER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops_common.items.collectibles_readers.YEARS_INFO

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

### holiday_ops_common.items.collectibles_readers.YEARS_INFO.YearType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.items.collectibles_readers.YEARS_INFO"
}

### holiday_ops_common.items.collectibles_readers.YEARS_INFO._checkCorrectYearNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (year)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.items.collectibles_readers.YEARS_INFO"
}

### holiday_ops_common.items.collectibles_readers.YEARS_INFO._initToyCollectionOffsets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.items.collectibles_readers.YEARS_INFO"
}

### holiday_ops_common.items.collectibles_readers.YEARS_INFO.allYearsDecreasingIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.items.collectibles_readers.YEARS_INFO"
}

### holiday_ops_common.items.collectibles_readers.YEARS_INFO.archiveYearsDecreasingIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.items.collectibles_readers.YEARS_INFO"
}

**Additional Topics:** File System and Packages

### holiday_ops_common.items.collectibles_readers.YEARS_INFO.convertYearToNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (year)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.items.collectibles_readers.YEARS_INFO"
}

### holiday_ops_common.items.collectibles_readers.YEARS_INFO.getCollectionKeyForYear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (year)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.items.collectibles_readers.YEARS_INFO"
}

### holiday_ops_common.items.collectibles_readers.YEARS_INFO.getToyCollectionBytesForYear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (year)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.items.collectibles_readers.YEARS_INFO"
}

### holiday_ops_common.items.collectibles_readers.YEARS_INFO.getToyCollectionMaxToyID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, year)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.items.collectibles_readers.YEARS_INFO"
}

### holiday_ops_common.items.collectibles_readers.YEARS_INFO.getToyCollectionOffsetForYear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (year)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.items.collectibles_readers.YEARS_INFO"
}

### holiday_ops_common.items.collectibles_readers._readCollection

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### holiday_ops_common.items.collectibles_readers._readCollections

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### holiday_ops_common.items.collectibles_readers._readToy

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### holiday_ops_common.items.collectibles_readers._readToys

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### holiday_ops_common.items.collectibles_readers.intern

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

## Relationships

- holiday_ops_common.items.collectibles_readers.YEARS_INFO - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops_common.items.collectibles_readers.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops_common.items.collectibles_readers.YEARS_INFO.archiveYearsDecreasingIter (Runtime class dictionary)
- holiday_ops_common.items.collectibles_readers.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops_common.items.collectibles_readers.YEARS_INFO._checkCorrectYearNum (Runtime class dictionary)
- holiday_ops_common.items.collectibles_readers.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops_common.items.collectibles_readers.YEARS_INFO.getCollectionKeyForYear (Runtime class dictionary)
- holiday_ops_common.items.collectibles_readers.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops_common.items.collectibles_readers.YEARS_INFO.allYearsDecreasingIter (Runtime class dictionary)
- holiday_ops_common.items.collectibles_readers.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops_common.items.collectibles_readers.YEARS_INFO.YearType (Runtime class dictionary)
- holiday_ops_common.items.collectibles_readers.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops_common.items.collectibles_readers.YEARS_INFO.getToyCollectionMaxToyID (Runtime class dictionary)
- holiday_ops_common.items.collectibles_readers.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops_common.items.collectibles_readers.YEARS_INFO.getToyCollectionOffsetForYear (Runtime class dictionary)
- holiday_ops_common.items.collectibles_readers.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops_common.items.collectibles_readers.YEARS_INFO.convertYearToNum (Runtime class dictionary)
- holiday_ops_common.items.collectibles_readers.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops_common.items.collectibles_readers.YEARS_INFO.getToyCollectionBytesForYear (Runtime class dictionary)
- holiday_ops_common.items.collectibles_readers.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops_common.items.collectibles_readers.YEARS_INFO._initToyCollectionOffsets (Runtime class dictionary)
- holiday_ops_common.items.collectibles_readers.ToyDropSources - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops_common.items.collectibles_readers.HOSoftException - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- holiday_ops_common.items.collectibles_readers - **IMPORTS** -> BigWorld (Runtime module namespace reference)