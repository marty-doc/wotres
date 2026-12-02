# holiday_ops_common.exception

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/holiday_ops_common.exception
- **Objects:** 14
- **Updated:** 2026-12-02 11:19:57

## Objects

### holiday_ops_common.exception

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/common/holiday_ops_common/exception.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "HOSoftException", 
    "SoftException", 
    "YEARS_INFO", 
    "absolute_import"
  ]
}

**Additional Topics:** Logging and Diagnostics

### holiday_ops_common.exception.HOSoftException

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

### holiday_ops_common.exception.SoftException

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

### holiday_ops_common.exception.YEARS_INFO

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

**Additional Topics:** Logging and Diagnostics

### holiday_ops_common.exception.YEARS_INFO.YearType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.exception.YEARS_INFO"
}

**Additional Topics:** Logging and Diagnostics

### holiday_ops_common.exception.YEARS_INFO._checkCorrectYearNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (year)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.exception.YEARS_INFO"
}

**Additional Topics:** Logging and Diagnostics

### holiday_ops_common.exception.YEARS_INFO._initToyCollectionOffsets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.exception.YEARS_INFO"
}

**Additional Topics:** Logging and Diagnostics

### holiday_ops_common.exception.YEARS_INFO.allYearsDecreasingIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.exception.YEARS_INFO"
}

**Additional Topics:** Logging and Diagnostics

### holiday_ops_common.exception.YEARS_INFO.archiveYearsDecreasingIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.exception.YEARS_INFO"
}

**Additional Topics:** File System and Packages, Logging and Diagnostics

### holiday_ops_common.exception.YEARS_INFO.convertYearToNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (year)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.exception.YEARS_INFO"
}

**Additional Topics:** Logging and Diagnostics

### holiday_ops_common.exception.YEARS_INFO.getCollectionKeyForYear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (year)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.exception.YEARS_INFO"
}

**Additional Topics:** Logging and Diagnostics

### holiday_ops_common.exception.YEARS_INFO.getToyCollectionBytesForYear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (year)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.exception.YEARS_INFO"
}

**Additional Topics:** Logging and Diagnostics

### holiday_ops_common.exception.YEARS_INFO.getToyCollectionMaxToyID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, year)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.exception.YEARS_INFO"
}

**Additional Topics:** Logging and Diagnostics

### holiday_ops_common.exception.YEARS_INFO.getToyCollectionOffsetForYear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (year)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.exception.YEARS_INFO"
}

**Additional Topics:** Logging and Diagnostics

## Relationships

- holiday_ops_common.exception.HOSoftException - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- holiday_ops_common.exception.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- holiday_ops_common.exception.YEARS_INFO - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops_common.exception.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops_common.exception.YEARS_INFO.archiveYearsDecreasingIter (Runtime class dictionary)
- holiday_ops_common.exception.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops_common.exception.YEARS_INFO._checkCorrectYearNum (Runtime class dictionary)
- holiday_ops_common.exception.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops_common.exception.YEARS_INFO.getCollectionKeyForYear (Runtime class dictionary)
- holiday_ops_common.exception.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops_common.exception.YEARS_INFO.allYearsDecreasingIter (Runtime class dictionary)
- holiday_ops_common.exception.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops_common.exception.YEARS_INFO.YearType (Runtime class dictionary)
- holiday_ops_common.exception.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops_common.exception.YEARS_INFO.getToyCollectionMaxToyID (Runtime class dictionary)
- holiday_ops_common.exception.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops_common.exception.YEARS_INFO.getToyCollectionOffsetForYear (Runtime class dictionary)
- holiday_ops_common.exception.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops_common.exception.YEARS_INFO.convertYearToNum (Runtime class dictionary)
- holiday_ops_common.exception.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops_common.exception.YEARS_INFO.getToyCollectionBytesForYear (Runtime class dictionary)
- holiday_ops_common.exception.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops_common.exception.YEARS_INFO._initToyCollectionOffsets (Runtime class dictionary)