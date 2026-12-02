# helpers.func_utils

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/helpers.func_utils
- **Objects:** 17
- **Updated:** 2026-12-02 11:18:15

## Objects

### helpers.func_utils

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/helpers/func_utils.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "BigWorld", 
    "FLASH_IMG_PREFIX", 
    "IS_DEVELOPMENT", 
    "LOG_DEBUG", 
    "absolute_import", 
    "callMethod", 
    "callback", 
    "debugDelay", 
    "freeze", 
    "intern", 
    "isDeveloperFunc", 
    "logFunc", 
    "oncePerPeriod", 
    "partial", 
    "replaceImgPrefix", 
    "sleep", 
    "time", 
    "wraps"
  ]
}

### helpers.func_utils.FLASH_IMG_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

img://

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### helpers.func_utils.IS_DEVELOPMENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### helpers.func_utils.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### helpers.func_utils.callMethod

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, methodName, *args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication

### helpers.func_utils.callback

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (delay, obj, methodName, *args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### helpers.func_utils.debugDelay

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (timeLag)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics, Timers and Scheduling

### helpers.func_utils.freeze

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.func_utils.intern

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

intern(string) -> string

``Intern'' the given string.  This enters the string in the (global)
table of interned strings whose purpose is to speed up dictionary lookups.
Return the string itself or the previously interned string object with the
same value.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Physics and Movement

### helpers.func_utils.isDeveloperFunc

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.func_utils.logFunc

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.func_utils.oncePerPeriod

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (period)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.func_utils.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.func_utils.replaceImgPrefix

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (path)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### helpers.func_utils.sleep

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

sleep(seconds)

Delay execution for a given number of seconds.  The argument may be
a floating point number for subsecond precision.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Timers and Scheduling

### helpers.func_utils.time

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

time() -> floating point number

Return the current time in seconds since the Epoch.
Fractions of a second may be present if the system clock provides them.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration

### helpers.func_utils.wraps

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- helpers.func_utils.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- helpers.func_utils - **IMPORTS** -> BigWorld (Runtime module namespace reference)