# rent_common

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/rent_common
- **Objects:** 8
- **Updated:** 2026-12-02 11:22:34

## Objects

### rent_common

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/rent_common.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "CREDITS_TO_GOLD_CONVERSION_RATE", 
    "GOLD_TO_CREDITS_CONVERSION_RATE", 
    "RENT_TYPE_TO_DURATION", 
    "SeasonRentDuration", 
    "calculateSeasonRentPrice", 
    "division", 
    "isWithinMaxRentTime", 
    "makeRentID", 
    "parseRentID"
  ]
}

### rent_common.CREDITS_TO_GOLD_CONVERSION_RATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.0025

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Progression and Economy

### rent_common.GOLD_TO_CREDITS_CONVERSION_RATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

400

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Progression and Economy

### rent_common.SeasonRentDuration

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "ENTIRE_SEASON", 
    "SEASON_CYCLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### rent_common.calculateSeasonRentPrice

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (priceForLastCycle, priceForSeason, currentCycleIdx, numCycles)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### rent_common.isWithinMaxRentTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (maxRentDuration, rentLeftTime, daysToRent)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### rent_common.makeRentID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rentType, packageID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### rent_common.parseRentID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rentID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- rent_common.SeasonRentDuration - **INHERITS** -> __builtin__.object (Runtime class __bases__)