# prestige_system

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/prestige_system
- **Objects:** 19
- **Updated:** 2026-12-02 11:22:30

## Objects

### prestige_system

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/prestige_system/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "LOG_DEBUG", 
    "LOG_DEBUG_DEV", 
    "PrestigeConstants", 
    "TYPE_CHECKING", 
    "_g_cache", 
    "absolute_import", 
    "applyOverridePoints", 
    "buildDossiers2Cache", 
    "computeAllPrestigePoints", 
    "computeLevelCost", 
    "computePrestigeCache", 
    "computePrestigePoints", 
    "copy", 
    "getCache", 
    "getDossiers2Cache", 
    "lrange", 
    "preprocessLevels", 
    "prestige_common", 
    "prestige_milestones_common", 
    "viewvalues", 
    "zip"
  ]
}

**Additional Topics:** Platform and System Integration

### prestige_system.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics, Platform and System Integration

### prestige_system.LOG_DEBUG_DEV

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics, Platform and System Integration

### prestige_system.PrestigeConstants

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "GRADES_NUMBER", 
    "GRADE_MIN_LEVEL", 
    "MAX_GRADE_MARK_ID", 
    "PRESTIGE_MAX_LEVEL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Platform and System Integration

### prestige_system.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Platform and System Integration

### prestige_system.applyOverridePoints

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

### prestige_system.buildDossiers2Cache

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

### prestige_system.computeAllPrestigePoints

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (defaultLevels, overrideItems, allVehicleDescrs, defaultLevelCostArgs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

### prestige_system.computeLevelCost

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (levelCostArgs, levels)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

### prestige_system.computePrestigeCache

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

### prestige_system.computePrestigePoints

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (override)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

### prestige_system.copy

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (x)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

### prestige_system.getCache

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

### prestige_system.getDossiers2Cache

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

### prestige_system.lrange

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

range(stop) -> list of integers
range(start, stop[, step]) -> list of integers

Return a list containing an arithmetic progression of integers.
range(i, j) returns [i, i+1, i+2, ..., j-1]; start (!) defaults to 0.
When step is given, it specifies the increment (or decrement).
For example, range(4) returns [0, 1, 2, 3].  The end point is omitted!
These are exactly the valid indices for a list of 4 elements.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration, Progression and Economy

### prestige_system.preprocessLevels

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (levels)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

### prestige_system.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### prestige_system.zip

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

izip(iter1 [,iter2 [...]]) --> izip object

Return a izip object whose .next() method returns a tuple where
the i-th element comes from the i-th iterable argument.  The .next()
method continues until the shortest iterable in the argument sequence
is exhausted and then it raises StopIteration.  Works like the zip()
function but consumes less memory by returning an iterator instead of
a list.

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

**Additional Topics:** Platform and System Integration

### prestige_system.zip.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "prestige_system.zip"
}

**Additional Topics:** Platform and System Integration

## Relationships

- prestige_system - **IMPORTS** -> prestige_system.prestige_milestones_common (Runtime module namespace reference)
- prestige_system.PrestigeConstants - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- prestige_system - **IMPORTS** -> prestige_system.prestige_common (Runtime module namespace reference)
- prestige_system.zip - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- prestige_system.zip - **DECLARES_METHOD** -> prestige_system.zip.next (Runtime class dictionary)