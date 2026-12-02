# prestige_system.prestige_common

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/prestige_system.prestige_common
- **Objects:** 21
- **Updated:** 2026-12-02 11:22:30

## Objects

### prestige_system.prestige_common

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/prestige_system/prestige_common.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "IS_CLIENT", 
    "PrestigeConfig", 
    "PrestigeGrade", 
    "absolute_import", 
    "computePrestigeCache", 
    "getCache", 
    "typing"
  ]
}

**Additional Topics:** Platform and System Integration

### prestige_system.prestige_common.IS_CLIENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Client-Server Communication, Platform and System Integration

### prestige_system.prestige_common.PrestigeConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "GradeKeys", 
    "defaultMaxLevel", 
    "getSortedGrades", 
    "getSortedMainGrades", 
    "getVehiclePoints", 
    "grades", 
    "isEnabled", 
    "prestigeCoefficient", 
    "prestigePoints"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Platform and System Integration, Resources and Configuration

### prestige_system.prestige_common.PrestigeConfig.GradeKeys

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "prestige_system.prestige_common.PrestigeConfig"
}

**Additional Topics:** Platform and System Integration, Resources and Configuration

### prestige_system.prestige_common.PrestigeConfig.defaultMaxLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "prestige_system.prestige_common.PrestigeConfig"
}

**Additional Topics:** Platform and System Integration, Resources and Configuration

### prestige_system.prestige_common.PrestigeConfig.getSortedGrades

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "prestige_system.prestige_common.PrestigeConfig"
}

**Additional Topics:** Platform and System Integration, Resources and Configuration

### prestige_system.prestige_common.PrestigeConfig.getSortedMainGrades

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "prestige_system.prestige_common.PrestigeConfig"
}

**Additional Topics:** Platform and System Integration, Resources and Configuration

### prestige_system.prestige_common.PrestigeConfig.getVehiclePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "prestige_system.prestige_common.PrestigeConfig"
}

**Additional Topics:** Platform and System Integration, Resources and Configuration, Vehicles

### prestige_system.prestige_common.PrestigeConfig.grades

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "prestige_system.prestige_common.PrestigeConfig"
}

**Additional Topics:** Platform and System Integration, Resources and Configuration

### prestige_system.prestige_common.PrestigeConfig.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "prestige_system.prestige_common.PrestigeConfig"
}

**Additional Topics:** Platform and System Integration, Resources and Configuration

### prestige_system.prestige_common.PrestigeConfig.prestigeCoefficient

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "prestige_system.prestige_common.PrestigeConfig"
}

**Additional Topics:** Platform and System Integration, Resources and Configuration

### prestige_system.prestige_common.PrestigeConfig.prestigePoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "prestige_system.prestige_common.PrestigeConfig"
}

**Additional Topics:** Platform and System Integration, Resources and Configuration

### prestige_system.prestige_common.PrestigeGrade

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_PrestigeGrade(level, prestigeMarkID, main)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "level", 
    "main", 
    "prestigeMarkID"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Platform and System Integration

### prestige_system.prestige_common.PrestigeGrade._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "prestige_system.prestige_common.PrestigeGrade"
}

**Additional Topics:** Platform and System Integration

### prestige_system.prestige_common.PrestigeGrade._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _PrestigeGrade object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "prestige_system.prestige_common.PrestigeGrade"
}

**Additional Topics:** Platform and System Integration

### prestige_system.prestige_common.PrestigeGrade._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _PrestigeGrade object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "prestige_system.prestige_common.PrestigeGrade"
}

**Additional Topics:** Platform and System Integration

### prestige_system.prestige_common.PrestigeGrade.level

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "prestige_system.prestige_common.PrestigeGrade"
}

**Additional Topics:** Platform and System Integration

### prestige_system.prestige_common.PrestigeGrade.main

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "prestige_system.prestige_common.PrestigeGrade"
}

**Additional Topics:** Platform and System Integration

### prestige_system.prestige_common.PrestigeGrade.prestigeMarkID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "prestige_system.prestige_common.PrestigeGrade"
}

**Additional Topics:** Platform and System Integration

### prestige_system.prestige_common.computePrestigeCache

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

### prestige_system.prestige_common.getCache

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

## Relationships

- prestige_system.prestige_common.PrestigeGrade - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- prestige_system.prestige_common.PrestigeGrade - **DECLARES_PROPERTY** -> prestige_system.prestige_common.PrestigeGrade.level (Runtime property descriptor)
- prestige_system.prestige_common.PrestigeGrade - **DECLARES_METHOD** -> prestige_system.prestige_common.PrestigeGrade._make (Runtime class dictionary)
- prestige_system.prestige_common.PrestigeGrade - **DECLARES_METHOD** -> prestige_system.prestige_common.PrestigeGrade._replace (Runtime class dictionary)
- prestige_system.prestige_common.PrestigeGrade - **DECLARES_METHOD** -> prestige_system.prestige_common.PrestigeGrade._asdict (Runtime class dictionary)
- prestige_system.prestige_common.PrestigeGrade - **DECLARES_PROPERTY** -> prestige_system.prestige_common.PrestigeGrade.main (Runtime property descriptor)
- prestige_system.prestige_common.PrestigeGrade - **DECLARES_PROPERTY** -> prestige_system.prestige_common.PrestigeGrade.prestigeMarkID (Runtime property descriptor)
- prestige_system.prestige_common.PrestigeConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- prestige_system.prestige_common.PrestigeConfig - **DECLARES_PROPERTY** -> prestige_system.prestige_common.PrestigeConfig.prestigeCoefficient (Runtime property descriptor)
- prestige_system.prestige_common.PrestigeConfig - **DECLARES_METHOD** -> prestige_system.prestige_common.PrestigeConfig.getSortedMainGrades (Runtime class dictionary)
- prestige_system.prestige_common.PrestigeConfig - **DECLARES_PROPERTY** -> prestige_system.prestige_common.PrestigeConfig.prestigePoints (Runtime property descriptor)
- prestige_system.prestige_common.PrestigeConfig - **DECLARES_PROPERTY** -> prestige_system.prestige_common.PrestigeConfig.isEnabled (Runtime property descriptor)
- prestige_system.prestige_common.PrestigeConfig - **DECLARES_PROPERTY** -> prestige_system.prestige_common.PrestigeConfig.defaultMaxLevel (Runtime property descriptor)
- prestige_system.prestige_common.PrestigeConfig - **DECLARES_METHOD** -> prestige_system.prestige_common.PrestigeConfig.getSortedGrades (Runtime class dictionary)
- prestige_system.prestige_common.PrestigeConfig - **DECLARES_PROPERTY** -> prestige_system.prestige_common.PrestigeConfig.grades (Runtime property descriptor)
- prestige_system.prestige_common.PrestigeConfig - **DECLARES_METHOD** -> prestige_system.prestige_common.PrestigeConfig.GradeKeys (Runtime class dictionary)
- prestige_system.prestige_common.PrestigeConfig - **DECLARES_METHOD** -> prestige_system.prestige_common.PrestigeConfig.getVehiclePoints (Runtime class dictionary)
- prestige_system.prestige_common - **IMPORTS** -> typing (Runtime module namespace reference)