# holiday_ops_common.bonus_reader

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/holiday_ops_common.bonus_reader
- **Objects:** 18
- **Updated:** 2026-12-02 11:19:55

## Objects

### holiday_ops_common.bonus_reader

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/common/holiday_ops_common/bonus_reader.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "HOSoftException", 
    "YEARS", 
    "YEARS_INFO", 
    "absolute_import", 
    "collectibles", 
    "holiday_ops", 
    "readBonusHOToy"
  ]
}

### holiday_ops_common.bonus_reader.HOSoftException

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

### holiday_ops_common.bonus_reader.YEARS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ARCHIVE", 
    "YEAR27", 
    "getFullYearNumFromYearStr", 
    "getYearNumFromYearStr", 
    "getYearStrFromYearNum"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops_common.bonus_reader.YEARS.getFullYearNumFromYearStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (yearStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.bonus_reader.YEARS"
}

### holiday_ops_common.bonus_reader.YEARS.getYearNumFromYearStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (yearStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.bonus_reader.YEARS"
}

### holiday_ops_common.bonus_reader.YEARS.getYearStrFromYearNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (yearNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.bonus_reader.YEARS"
}

### holiday_ops_common.bonus_reader.YEARS_INFO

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

### holiday_ops_common.bonus_reader.YEARS_INFO.YearType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.bonus_reader.YEARS_INFO"
}

### holiday_ops_common.bonus_reader.YEARS_INFO._checkCorrectYearNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (year)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.bonus_reader.YEARS_INFO"
}

### holiday_ops_common.bonus_reader.YEARS_INFO._initToyCollectionOffsets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.bonus_reader.YEARS_INFO"
}

### holiday_ops_common.bonus_reader.YEARS_INFO.allYearsDecreasingIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.bonus_reader.YEARS_INFO"
}

### holiday_ops_common.bonus_reader.YEARS_INFO.archiveYearsDecreasingIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.bonus_reader.YEARS_INFO"
}

**Additional Topics:** File System and Packages

### holiday_ops_common.bonus_reader.YEARS_INFO.convertYearToNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (year)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.bonus_reader.YEARS_INFO"
}

### holiday_ops_common.bonus_reader.YEARS_INFO.getCollectionKeyForYear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (year)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.bonus_reader.YEARS_INFO"
}

### holiday_ops_common.bonus_reader.YEARS_INFO.getToyCollectionBytesForYear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (year)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.bonus_reader.YEARS_INFO"
}

### holiday_ops_common.bonus_reader.YEARS_INFO.getToyCollectionMaxToyID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, year)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.bonus_reader.YEARS_INFO"
}

### holiday_ops_common.bonus_reader.YEARS_INFO.getToyCollectionOffsetForYear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (year)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.bonus_reader.YEARS_INFO"
}

### holiday_ops_common.bonus_reader.readBonusHOToy

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonus, name, section, eventType, year, checkLimit)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- holiday_ops_common.bonus_reader - **IMPORTS** -> holiday_ops_common.items.collectibles (Runtime module namespace reference)
- holiday_ops_common.bonus_reader.YEARS_INFO - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops_common.bonus_reader.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops_common.bonus_reader.YEARS_INFO.archiveYearsDecreasingIter (Runtime class dictionary)
- holiday_ops_common.bonus_reader.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops_common.bonus_reader.YEARS_INFO._checkCorrectYearNum (Runtime class dictionary)
- holiday_ops_common.bonus_reader.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops_common.bonus_reader.YEARS_INFO.getCollectionKeyForYear (Runtime class dictionary)
- holiday_ops_common.bonus_reader.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops_common.bonus_reader.YEARS_INFO.allYearsDecreasingIter (Runtime class dictionary)
- holiday_ops_common.bonus_reader.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops_common.bonus_reader.YEARS_INFO.YearType (Runtime class dictionary)
- holiday_ops_common.bonus_reader.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops_common.bonus_reader.YEARS_INFO.getToyCollectionMaxToyID (Runtime class dictionary)
- holiday_ops_common.bonus_reader.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops_common.bonus_reader.YEARS_INFO.getToyCollectionOffsetForYear (Runtime class dictionary)
- holiday_ops_common.bonus_reader.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops_common.bonus_reader.YEARS_INFO.convertYearToNum (Runtime class dictionary)
- holiday_ops_common.bonus_reader.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops_common.bonus_reader.YEARS_INFO.getToyCollectionBytesForYear (Runtime class dictionary)
- holiday_ops_common.bonus_reader.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops_common.bonus_reader.YEARS_INFO._initToyCollectionOffsets (Runtime class dictionary)
- holiday_ops_common.bonus_reader - **IMPORTS** -> holiday_ops_common.items.holiday_ops (Runtime module namespace reference)
- holiday_ops_common.bonus_reader.YEARS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops_common.bonus_reader.YEARS - **DECLARES_METHOD** -> holiday_ops_common.bonus_reader.YEARS.getYearStrFromYearNum (Runtime class dictionary)
- holiday_ops_common.bonus_reader.YEARS - **DECLARES_METHOD** -> holiday_ops_common.bonus_reader.YEARS.getYearNumFromYearStr (Runtime class dictionary)
- holiday_ops_common.bonus_reader.YEARS - **DECLARES_METHOD** -> holiday_ops_common.bonus_reader.YEARS.getFullYearNumFromYearStr (Runtime class dictionary)
- holiday_ops_common.bonus_reader.HOSoftException - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)