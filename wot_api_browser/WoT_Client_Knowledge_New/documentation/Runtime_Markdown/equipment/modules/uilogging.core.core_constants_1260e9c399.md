# uilogging.core.core_constants

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/uilogging.core.core_constants
- **Objects:** 23
- **Updated:** 2026-12-02 11:23:12

## Objects

### uilogging.core.core_constants

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/uilogging/core/core_constants.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "AUTH_TOKEN_REQUEST_TIMEOUT", 
    "DEFAULT_COMPRESSION_LEVEL", 
    "ENSURE_SESSION_TICK", 
    "Enum", 
    "FINAL_FLUSH_TIMEOUT", 
    "HTTP_DEFAULT_TIMEOUT", 
    "HTTP_OK_STATUS", 
    "HTTP_SESSION_EXPIRED", 
    "HttpHeaders", 
    "LOGS_FORCE_SEND_PERIOD", 
    "LOGS_MAX_COUNT_PER_SEND", 
    "LOGS_MAX_QUEUE_SIZE", 
    "LOGS_SEND_PERIOD", 
    "LOG_RECORD_MAX_PROPERTIES_COUNT", 
    "MAX_SESSION_GET_RETRIES", 
    "MIN_SESSION_LIFE_TIME", 
    "REQUEST_SESSION_TIMEOUT", 
    "REQUEST_TIMEOUT", 
    "RETRY_REQUEST_SESSION_DELAY", 
    "absolute_import"
  ]
}

**Additional Topics:** Logging and Diagnostics

### uilogging.core.core_constants.AUTH_TOKEN_REQUEST_TIMEOUT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

35.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Client-Server Communication, Logging and Diagnostics, Missions and Objectives, Security and Validation

### uilogging.core.core_constants.DEFAULT_COMPRESSION_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.core.core_constants.ENSURE_SESSION_TICK

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Logging and Diagnostics, Timers and Scheduling

### uilogging.core.core_constants.Enum

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Generic enumeration.

    Derive from this class to define new enumerations.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Logging and Diagnostics

### uilogging.core.core_constants.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.core_constants.Enum"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.core.core_constants.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.core_constants.Enum"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.core.core_constants.FINAL_FLUSH_TIMEOUT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Logging and Diagnostics, Timers and Scheduling

### uilogging.core.core_constants.HTTP_DEFAULT_TIMEOUT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

30

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Logging and Diagnostics, Timers and Scheduling

### uilogging.core.core_constants.HTTP_OK_STATUS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

200

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.core.core_constants.HTTP_SESSION_EXPIRED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

498

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.core.core_constants.HttpHeaders

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "AUTH_TOKEN", 
    "CONTENT_TYPE", 
    "USER_ID", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

**Additional Topics:** Logging and Diagnostics

### uilogging.core.core_constants.HttpHeaders._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.core_constants.HttpHeaders"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.core.core_constants.LOGS_FORCE_SEND_PERIOD

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

600.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.core.core_constants.LOGS_MAX_COUNT_PER_SEND

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

50

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.core.core_constants.LOGS_MAX_QUEUE_SIZE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5000

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Logging and Diagnostics, Matchmaker and Matchmaking

### uilogging.core.core_constants.LOGS_SEND_PERIOD

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.core.core_constants.LOG_RECORD_MAX_PROPERTIES_COUNT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1000

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.core.core_constants.MAX_SESSION_GET_RETRIES

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.core.core_constants.MIN_SESSION_LIFE_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.core.core_constants.REQUEST_SESSION_TIMEOUT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

96.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Client-Server Communication, Logging and Diagnostics, Missions and Objectives, Timers and Scheduling

### uilogging.core.core_constants.REQUEST_TIMEOUT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

60.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Client-Server Communication, Logging and Diagnostics, Missions and Objectives, Timers and Scheduling

### uilogging.core.core_constants.RETRY_REQUEST_SESSION_DELAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Client-Server Communication, Logging and Diagnostics, Missions and Objectives, Timers and Scheduling

## Relationships

- uilogging.core.core_constants.HttpHeaders - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- uilogging.core.core_constants.HttpHeaders - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.core.core_constants.HttpHeaders - **DECLARES_METHOD** -> uilogging.core.core_constants.HttpHeaders._member_type_ (Runtime class dictionary)
- uilogging.core.core_constants.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- uilogging.core.core_constants.Enum - **DECLARES_METHOD** -> uilogging.core.core_constants.Enum._member_type_ (Runtime class dictionary)
- uilogging.core.core_constants.Enum - **DECLARES_METHOD** -> uilogging.core.core_constants.Enum._convert (Runtime class dictionary)