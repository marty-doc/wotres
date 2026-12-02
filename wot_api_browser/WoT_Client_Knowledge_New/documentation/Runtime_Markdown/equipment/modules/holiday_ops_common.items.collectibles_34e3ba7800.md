# holiday_ops_common.items.collectibles

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/holiday_ops_common.items.collectibles
- **Objects:** 32
- **Updated:** 2026-12-02 11:19:58

## Objects

### holiday_ops_common.items.collectibles

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/common/holiday_ops_common/items/collectibles.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "CollectionDescriptor", 
    "EmptyCollection", 
    "IS_CLIENT", 
    "IS_WEB", 
    "LOG_CURRENT_EXCEPTION", 
    "ResMgr", 
    "ToyDescriptor", 
    "YEARS", 
    "YEARS_INFO", 
    "_CONFIG_FILE", 
    "_readCollections", 
    "absolute_import", 
    "g_cache", 
    "init", 
    "singleton", 
    "viewitems", 
    "viewvalues"
  ]
}

### holiday_ops_common.items.collectibles.CollectionDescriptor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_CollectionDescriptor__cfg"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Python API and Object Model, XML and Game Configuration

### holiday_ops_common.items.collectibles.IS_CLIENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Client-Server Communication

### holiday_ops_common.items.collectibles.IS_WEB

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### holiday_ops_common.items.collectibles.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### holiday_ops_common.items.collectibles.ResMgr

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "openSection", 
    "purge"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration

### holiday_ops_common.items.collectibles.ResMgr.openSection

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.items.collectibles.ResMgr"
}

**Additional Topics:** Resources and Configuration, File System and Packages, XML and Game Configuration

### holiday_ops_common.items.collectibles.ResMgr.purge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.items.collectibles.ResMgr"
}

**Additional Topics:** Resources and Configuration

### holiday_ops_common.items.collectibles.ToyDescriptor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_ToyDescriptor__cfg", 
    "hasPrefab"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Python API and Object Model, XML and Game Configuration

### holiday_ops_common.items.collectibles.ToyDescriptor.hasPrefab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.items.collectibles.ToyDescriptor"
}

**Additional Topics:** Python API and Object Model, XML and Game Configuration

### holiday_ops_common.items.collectibles.YEARS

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

### holiday_ops_common.items.collectibles.YEARS.getFullYearNumFromYearStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (yearStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.items.collectibles.YEARS"
}

### holiday_ops_common.items.collectibles.YEARS.getYearNumFromYearStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (yearStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.items.collectibles.YEARS"
}

### holiday_ops_common.items.collectibles.YEARS.getYearStrFromYearNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (yearNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.items.collectibles.YEARS"
}

### holiday_ops_common.items.collectibles.YEARS_INFO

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

### holiday_ops_common.items.collectibles.YEARS_INFO.YearType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.items.collectibles.YEARS_INFO"
}

### holiday_ops_common.items.collectibles.YEARS_INFO._checkCorrectYearNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (year)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.items.collectibles.YEARS_INFO"
}

### holiday_ops_common.items.collectibles.YEARS_INFO._initToyCollectionOffsets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.items.collectibles.YEARS_INFO"
}

### holiday_ops_common.items.collectibles.YEARS_INFO.allYearsDecreasingIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.items.collectibles.YEARS_INFO"
}

### holiday_ops_common.items.collectibles.YEARS_INFO.archiveYearsDecreasingIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.items.collectibles.YEARS_INFO"
}

**Additional Topics:** File System and Packages

### holiday_ops_common.items.collectibles.YEARS_INFO.convertYearToNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (year)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.items.collectibles.YEARS_INFO"
}

### holiday_ops_common.items.collectibles.YEARS_INFO.getCollectionKeyForYear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (year)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.items.collectibles.YEARS_INFO"
}

### holiday_ops_common.items.collectibles.YEARS_INFO.getToyCollectionBytesForYear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (year)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.items.collectibles.YEARS_INFO"
}

### holiday_ops_common.items.collectibles.YEARS_INFO.getToyCollectionMaxToyID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, year)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.items.collectibles.YEARS_INFO"
}

### holiday_ops_common.items.collectibles.YEARS_INFO.getToyCollectionOffsetForYear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (year)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_common.items.collectibles.YEARS_INFO"
}

### holiday_ops_common.items.collectibles._CONFIG_FILE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/item_defs/collectibles/collectibles.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Resources and Configuration

### holiday_ops_common.items.collectibles._readCollections

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### holiday_ops_common.items.collectibles.g_cache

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
  "class": "holiday_ops_common.items.collectibles.g_cache"
}

### holiday_ops_common.items.collectibles.init

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (verbose=False, nofail=True)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### holiday_ops_common.items.collectibles.singleton

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### holiday_ops_common.items.collectibles.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### holiday_ops_common.items.collectibles.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- holiday_ops_common.items.collectibles.YEARS_INFO - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops_common.items.collectibles.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops_common.items.collectibles.YEARS_INFO.archiveYearsDecreasingIter (Runtime class dictionary)
- holiday_ops_common.items.collectibles.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops_common.items.collectibles.YEARS_INFO._checkCorrectYearNum (Runtime class dictionary)
- holiday_ops_common.items.collectibles.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops_common.items.collectibles.YEARS_INFO.getCollectionKeyForYear (Runtime class dictionary)
- holiday_ops_common.items.collectibles.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops_common.items.collectibles.YEARS_INFO.allYearsDecreasingIter (Runtime class dictionary)
- holiday_ops_common.items.collectibles.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops_common.items.collectibles.YEARS_INFO.YearType (Runtime class dictionary)
- holiday_ops_common.items.collectibles.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops_common.items.collectibles.YEARS_INFO.getToyCollectionMaxToyID (Runtime class dictionary)
- holiday_ops_common.items.collectibles.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops_common.items.collectibles.YEARS_INFO.getToyCollectionOffsetForYear (Runtime class dictionary)
- holiday_ops_common.items.collectibles.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops_common.items.collectibles.YEARS_INFO.convertYearToNum (Runtime class dictionary)
- holiday_ops_common.items.collectibles.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops_common.items.collectibles.YEARS_INFO.getToyCollectionBytesForYear (Runtime class dictionary)
- holiday_ops_common.items.collectibles.YEARS_INFO - **DECLARES_METHOD** -> holiday_ops_common.items.collectibles.YEARS_INFO._initToyCollectionOffsets (Runtime class dictionary)
- holiday_ops_common.items.collectibles.YEARS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops_common.items.collectibles.YEARS - **DECLARES_METHOD** -> holiday_ops_common.items.collectibles.YEARS.getYearStrFromYearNum (Runtime class dictionary)
- holiday_ops_common.items.collectibles.YEARS - **DECLARES_METHOD** -> holiday_ops_common.items.collectibles.YEARS.getYearNumFromYearStr (Runtime class dictionary)
- holiday_ops_common.items.collectibles.YEARS - **DECLARES_METHOD** -> holiday_ops_common.items.collectibles.YEARS.getFullYearNumFromYearStr (Runtime class dictionary)
- holiday_ops_common.items.collectibles - **EXPOSES_RUNTIME_INSTANCE** -> holiday_ops_common.items.collectibles.g_cache (Instance found in module global namespace)
- holiday_ops_common.items.collectibles.ResMgr - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops_common.items.collectibles.ResMgr - **DECLARES_METHOD** -> holiday_ops_common.items.collectibles.ResMgr.purge (Runtime class dictionary)
- holiday_ops_common.items.collectibles.ResMgr - **DECLARES_METHOD** -> holiday_ops_common.items.collectibles.ResMgr.openSection (Runtime class dictionary)
- holiday_ops_common.items.collectibles.ToyDescriptor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops_common.items.collectibles.ToyDescriptor - **DECLARES_METHOD** -> holiday_ops_common.items.collectibles.ToyDescriptor.hasPrefab (Runtime class dictionary)
- holiday_ops_common.items.collectibles.CollectionDescriptor - **INHERITS** -> __builtin__.object (Runtime class __bases__)