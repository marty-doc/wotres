# holiday_ops.helpers.ho_time_utils

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/holiday_ops.helpers.ho_time_utils
- **Objects:** 5
- **Updated:** 2026-12-02 11:19:45

## Objects

### holiday_ops.helpers.ho_time_utils

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/helpers/ho_time_utils.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "BigWorld", 
    "ONE_DAY", 
    "absolute_import", 
    "getServerGameDay", 
    "getServerUTCTime", 
    "getStartOfNewGameDayOffset"
  ]
}

### holiday_ops.helpers.ho_time_utils.ONE_DAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

86400

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### holiday_ops.helpers.ho_time_utils.getServerGameDay

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication

### holiday_ops.helpers.ho_time_utils.getServerUTCTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication

### holiday_ops.helpers.ho_time_utils.getStartOfNewGameDayOffset

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- holiday_ops.helpers.ho_time_utils - **IMPORTS** -> BigWorld (Runtime module namespace reference)