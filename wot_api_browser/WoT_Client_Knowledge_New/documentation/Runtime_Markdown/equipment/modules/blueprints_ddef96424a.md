# blueprints

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/blueprints
- **Objects:** 22
- **Updated:** 2026-12-02 10:57:51

## Objects

### blueprints

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/blueprints/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "BlueprintTypes", 
    "BlueprintsException", 
    "FragmentLayouts", 
    "FragmentTypes", 
    "IS_CLIENT", 
    "LOG_CURRENT_EXCEPTION", 
    "MAX_VEHICLE_LEVEL", 
    "MIN_VEHICLE_LEVEL", 
    "SoftException", 
    "_CONFIG_FILE", 
    "_getAllDisabledVehicles", 
    "_readBlueprints", 
    "_readConversionCoefs", 
    "absolute_import", 
    "g_cache", 
    "getAllResearchableVehicles", 
    "getAllowedVehiclesForBlueprints", 
    "getHelperCache", 
    "init", 
    "isNationResearchedForBlueprints", 
    "makeDefaults", 
    "nations", 
    "readConfig", 
    "singleton", 
    "typing", 
    "wipe", 
    "xrange"
  ]
}

### blueprints.BlueprintsException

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

**Additional Topics:** Logging and Diagnostics

### blueprints.IS_CLIENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Client-Server Communication

### blueprints.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### blueprints.MAX_VEHICLE_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

11

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Vehicles

### blueprints.MIN_VEHICLE_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Vehicles

### blueprints.SoftException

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

### blueprints._CONFIG_FILE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

scripts/server_xml/blueprints.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Resources and Configuration

### blueprints._getAllDisabledVehicles

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### blueprints._readBlueprints

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reader, subsectionName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### blueprints._readConversionCoefs

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (section, subsectionName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### blueprints.g_cache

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
  "class": "blueprints.g_cache"
}

### blueprints.getAllResearchableVehicles

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy, Vehicles

### blueprints.getAllowedVehiclesForBlueprints

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (unlocks, initialUnlocks)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles

### blueprints.getHelperCache

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### blueprints.init

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (gameParams=, nofail=True)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### blueprints.isNationResearchedForBlueprints

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (nationID, defaultUnlocks, unlocks)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy

### blueprints.makeDefaults

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### blueprints.readConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (verbose, **overrides)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration

### blueprints.singleton

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### blueprints.wipe

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (blueprints_cfg, pdata, leaveGold)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### blueprints.xrange

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

xrange(stop) -> xrange object
xrange(start, stop[, step]) -> xrange object

Like range(), but instead of returning a list, returns an object that
generates the numbers in the range on demand.  For looping, this is 
slightly faster than range() and more memory efficient.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

## Relationships

- blueprints.xrange - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- blueprints.BlueprintsException - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- blueprints - **IMPORTS** -> blueprints.FragmentTypes (Runtime module namespace reference)
- blueprints - **IMPORTS** -> nations (Runtime module namespace reference)
- blueprints.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- blueprints - **EXPOSES_RUNTIME_INSTANCE** -> blueprints.g_cache (Instance found in module global namespace)
- blueprints - **IMPORTS** -> blueprints.BlueprintTypes (Runtime module namespace reference)
- blueprints - **IMPORTS** -> blueprints.FragmentLayouts (Runtime module namespace reference)
- blueprints - **IMPORTS** -> typing (Runtime module namespace reference)