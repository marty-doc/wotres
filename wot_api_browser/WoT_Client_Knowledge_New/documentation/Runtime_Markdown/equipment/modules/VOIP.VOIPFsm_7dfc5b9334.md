# VOIP.VOIPFsm

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/VOIP.VOIPFsm
- **Objects:** 12
- **Updated:** 2026-12-02 10:57:08

## Objects

### VOIP.VOIPFsm

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/VOIP/VOIPFsm.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "Event", 
    "VOIPFsm", 
    "VOIP_FSM_STATE", 
    "_STATE", 
    "_STATE_NAMES", 
    "_logger", 
    "absolute_import", 
    "logging", 
    "viewitems"
  ]
}

### VOIP.VOIPFsm.VOIPFsm

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_VOIPFsm__setState", 
    "getState", 
    "inNoneState", 
    "reset", 
    "start", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### VOIP.VOIPFsm.VOIPFsm._VOIPFsm__setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPFsm.VOIPFsm"
}

### VOIP.VOIPFsm.VOIPFsm.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPFsm.VOIPFsm"
}

### VOIP.VOIPFsm.VOIPFsm.inNoneState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPFsm.VOIPFsm"
}

### VOIP.VOIPFsm.VOIPFsm.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPFsm.VOIPFsm"
}

### VOIP.VOIPFsm.VOIPFsm.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPFsm.VOIPFsm"
}

### VOIP.VOIPFsm.VOIPFsm.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, voip)

**Attributes and Metadata (JSON):**

{
  "owner_class": "VOIP.VOIPFsm.VOIPFsm"
}

### VOIP.VOIPFsm.VOIP_FSM_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "INITIALIZED", 
    "INITIALIZING", 
    "JOINED_CHANNEL", 
    "JOINING_CHANNEL", 
    "LEAVING_CHANNEL", 
    "LOGGED_IN", 
    "LOGGING_IN", 
    "LOGGING_OUT", 
    "NONE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### VOIP.VOIPFsm._STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "INITIALIZED", 
    "INITIALIZING", 
    "JOINED_CHANNEL", 
    "JOINING_CHANNEL", 
    "LEAVING_CHANNEL", 
    "LOGGED_IN", 
    "LOGGING_IN", 
    "LOGGING_OUT", 
    "NONE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### VOIP.VOIPFsm._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Logging and Diagnostics

### VOIP.VOIPFsm.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- VOIP.VOIPFsm - **IMPORTS** -> logging (Runtime module namespace reference)
- VOIP.VOIPFsm.VOIP_FSM_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- VOIP.VOIPFsm - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- VOIP.VOIPFsm.VOIPFsm - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- VOIP.VOIPFsm.VOIPFsm - **DECLARES_METHOD** -> VOIP.VOIPFsm.VOIPFsm.reset (Runtime class dictionary)
- VOIP.VOIPFsm.VOIPFsm - **DECLARES_METHOD** -> VOIP.VOIPFsm.VOIPFsm.getState (Runtime class dictionary)
- VOIP.VOIPFsm.VOIPFsm - **DECLARES_METHOD** -> VOIP.VOIPFsm.VOIPFsm.inNoneState (Runtime class dictionary)
- VOIP.VOIPFsm.VOIPFsm - **DECLARES_METHOD** -> VOIP.VOIPFsm.VOIPFsm.update (Runtime class dictionary)
- VOIP.VOIPFsm.VOIPFsm - **DECLARES_METHOD** -> VOIP.VOIPFsm.VOIPFsm.start (Runtime class dictionary)
- VOIP.VOIPFsm.VOIPFsm - **DECLARES_METHOD** -> VOIP.VOIPFsm.VOIPFsm._VOIPFsm__setState (Runtime class dictionary)
- VOIP.VOIPFsm._STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- VOIP.VOIPFsm - **IMPORTS** -> Event (Runtime module namespace reference)