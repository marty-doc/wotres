# open_bundle_common.constants

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/open_bundle_common.constants
- **Objects:** 12
- **Updated:** 2026-12-02 11:22:24

## Objects

### open_bundle_common.constants

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

open_bundle/scripts/common/open_bundle_common/constants.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "MAX_X_COORDINATE", 
    "MAX_Y_COORDINATE", 
    "MIN_X_COORDINATE", 
    "MIN_Y_COORDINATE", 
    "OPEN_BUNDLE_CELL_TAGS", 
    "OPEN_BUNDLE_DATA_LIFETIME", 
    "OPEN_BUNDLE_FIXED_REWARD_LOGGING_OFFSET", 
    "OPEN_BUNDLE_GAME_PARAMS_KEY", 
    "OPEN_BUNDLE_MAX_CELLS", 
    "OPEN_BUNDLE_PDATA_KEY", 
    "OPEN_BUNDLE_TEMPLATES", 
    "absolute_import", 
    "timedelta"
  ]
}

**Additional Topics:** Store and Purchases

### open_bundle_common.constants.MAX_X_COORDINATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

12

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Store and Purchases

### open_bundle_common.constants.MAX_Y_COORDINATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Store and Purchases

### open_bundle_common.constants.MIN_X_COORDINATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Store and Purchases

### open_bundle_common.constants.MIN_Y_COORDINATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Store and Purchases

### open_bundle_common.constants.OPEN_BUNDLE_DATA_LIFETIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5184000.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Store and Purchases

### open_bundle_common.constants.OPEN_BUNDLE_FIXED_REWARD_LOGGING_OFFSET

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1000

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Logging and Diagnostics, Progression and Economy, Store and Purchases

### open_bundle_common.constants.OPEN_BUNDLE_GAME_PARAMS_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

open_bundle_config

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Store and Purchases

### open_bundle_common.constants.OPEN_BUNDLE_MAX_CELLS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

60

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Store and Purchases

### open_bundle_common.constants.OPEN_BUNDLE_PDATA_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

openBundle

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Store and Purchases

### open_bundle_common.constants.timedelta

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Difference between two datetime values.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "days", 
    "max", 
    "microseconds", 
    "min", 
    "resolution", 
    "seconds", 
    "total_seconds"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Store and Purchases

### open_bundle_common.constants.timedelta.total_seconds

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Total seconds in the duration.

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle_common.constants.timedelta"
}

**Additional Topics:** Store and Purchases

## Relationships

- open_bundle_common.constants.timedelta - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- open_bundle_common.constants.timedelta - **DECLARES_METHOD** -> open_bundle_common.constants.timedelta.total_seconds (Runtime class dictionary)