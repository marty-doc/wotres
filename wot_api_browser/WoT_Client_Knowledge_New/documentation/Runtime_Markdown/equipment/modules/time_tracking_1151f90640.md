# time_tracking

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/time_tracking
- **Objects:** 16
- **Updated:** 2026-12-02 11:23:06

## Objects

### time_tracking

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/time_tracking.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "DEFAULT_TICK_LENGTH", 
    "DEFAULT_TIME_LIMIT", 
    "IS_BASEAPP", 
    "IS_CELLAPP", 
    "LOG_TIME_WARNING", 
    "LOG_WARNING", 
    "SERVER_TICK_LENGTH", 
    "TimeTracker", 
    "absolute_import", 
    "division", 
    "incrTickOverspends", 
    "logTimeTracker", 
    "round_py2_style", 
    "sys", 
    "time", 
    "timetracked", 
    "wraps"
  ]
}

**Additional Topics:** Vehicle Physics and Movement

### time_tracking.DEFAULT_TICK_LENGTH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Timers and Scheduling, Vehicle Physics and Movement

### time_tracking.DEFAULT_TIME_LIMIT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.02

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Vehicle Physics and Movement

### time_tracking.IS_BASEAPP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** BigWorld Engine, Vehicle Physics and Movement

### time_tracking.IS_CELLAPP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** BigWorld Engine, Vehicle Physics and Movement

### time_tracking.LOG_TIME_WARNING

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics, Vehicle Physics and Movement

### time_tracking.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics, Vehicle Physics and Movement

### time_tracking.SERVER_TICK_LENGTH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Client-Server Communication, Timers and Scheduling, Vehicle Physics and Movement

### time_tracking.TimeTracker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "checkpoint"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Physics and Movement

### time_tracking.TimeTracker.checkpoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "time_tracking.TimeTracker"
}

**Additional Topics:** Vehicle Physics and Movement

### time_tracking.incrTickOverspends

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Timers and Scheduling, Vehicle Physics and Movement

### time_tracking.logTimeTracker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Physics and Movement

### time_tracking.round_py2_style

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Vehicle Physics and Movement

### time_tracking.time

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

**Additional Topics:** Platform and System Integration, Vehicle Physics and Movement

### time_tracking.timetracked

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func=, context=, timeLimit=0.02, tickLength=0.1)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Physics and Movement

### time_tracking.wraps

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Physics and Movement

## Relationships

- time_tracking - **IMPORTS** -> sys (Runtime module namespace reference)
- time_tracking.TimeTracker - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- time_tracking.TimeTracker - **DECLARES_METHOD** -> time_tracking.TimeTracker.checkpoint (Runtime class dictionary)