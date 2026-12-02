# last_stand_common.ls_utils.boosters

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/last_stand_common.ls_utils.boosters
- **Objects:** 5
- **Updated:** 2026-12-02 11:21:41

## Objects

### last_stand_common.ls_utils.boosters

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/common/last_stand_common/ls_utils/boosters.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "BOOSTER_FACTOR_OPERATIONS", 
    "absolute_import", 
    "applyBoosterFactors", 
    "getFactorsDiff", 
    "getVehicleBoosterFactorsComponent"
  ]
}

### last_stand_common.ls_utils.boosters.BOOSTER_FACTOR_OPERATIONS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ADD", 
    "ADD_PERCENT", 
    "ALL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Missions and Objectives

### last_stand_common.ls_utils.boosters.applyBoosterFactors

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value, factorName, factors)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### last_stand_common.ls_utils.boosters.getFactorsDiff

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (factors1, factors2)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### last_stand_common.ls_utils.boosters.getVehicleBoosterFactorsComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

## Relationships

- last_stand_common.ls_utils.boosters.BOOSTER_FACTOR_OPERATIONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)