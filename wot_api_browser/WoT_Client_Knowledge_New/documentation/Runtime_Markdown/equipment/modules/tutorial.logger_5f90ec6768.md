# tutorial.logger

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/tutorial.logger
- **Objects:** 11
- **Updated:** 2026-12-02 11:23:10

## Objects

### tutorial.logger

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/tutorial/logger.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "CURRENT_LOG_LEVEL", 
    "IS_DEVELOPMENT", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "LOG_LEVEL", 
    "LOG_MEMORY", 
    "LOG_REQUEST", 
    "LOG_WARNING", 
    "_doLog", 
    "absolute_import"
  ]
}

**Additional Topics:** Logging and Diagnostics

### tutorial.logger.CURRENT_LOG_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Logging and Diagnostics

### tutorial.logger.IS_DEVELOPMENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Logging and Diagnostics

### tutorial.logger.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### tutorial.logger.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### tutorial.logger.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### tutorial.logger.LOG_LEVEL

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "DEBUG", 
    "ERROR", 
    "MEMORY", 
    "REQUEST", 
    "WARNING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Logging and Diagnostics

### tutorial.logger.LOG_MEMORY

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### tutorial.logger.LOG_REQUEST

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Logging and Diagnostics, Missions and Objectives

### tutorial.logger.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### tutorial.logger._doLog

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

## Relationships

- tutorial.logger.LOG_LEVEL - **INHERITS** -> __builtin__.object (Runtime class __bases__)