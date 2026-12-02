# account_helpers.SyncController

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/account_helpers.SyncController
- **Objects:** 10
- **Updated:** 2026-12-02 10:57:13

## Objects

### account_helpers.SyncController

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/account_helpers/SyncController.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "AccountCommands", 
    "BigWorld", 
    "LOG_CODEPOINT_WARNING", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_ERROR", 
    "SyncController", 
    "absolute_import", 
    "partial", 
    "pickle", 
    "zlib"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### account_helpers.SyncController.LOG_CODEPOINT_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*kargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics

### account_helpers.SyncController.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics

### account_helpers.SyncController.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### account_helpers.SyncController.SyncController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_SyncController__STREAM_ERRORS_LIMIT", 
    "_SyncController__onSyncResponse", 
    "_SyncController__onSyncStreamComplete", 
    "destroy", 
    "request"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### account_helpers.SyncController.SyncController._SyncController__onSyncResponse

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.SyncController.SyncController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### account_helpers.SyncController.SyncController._SyncController__onSyncStreamComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, syncID, isSuccess, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.SyncController.SyncController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### account_helpers.SyncController.SyncController.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.SyncController.SyncController"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables

### account_helpers.SyncController.SyncController.request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, syncID, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "account_helpers.SyncController.SyncController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### account_helpers.SyncController.partial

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

**Additional Topics:** Entities and Components, Equipment and Consumables

## Relationships

- account_helpers.SyncController.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.SyncController - **IMPORTS** -> zlib (Runtime module namespace reference)
- account_helpers.SyncController - **IMPORTS** -> AccountCommands (Runtime module namespace reference)
- account_helpers.SyncController.SyncController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- account_helpers.SyncController.SyncController - **DECLARES_METHOD** -> account_helpers.SyncController.SyncController.destroy (Runtime class dictionary)
- account_helpers.SyncController.SyncController - **DECLARES_METHOD** -> account_helpers.SyncController.SyncController._SyncController__onSyncStreamComplete (Runtime class dictionary)
- account_helpers.SyncController.SyncController - **DECLARES_METHOD** -> account_helpers.SyncController.SyncController._SyncController__onSyncResponse (Runtime class dictionary)
- account_helpers.SyncController.SyncController - **DECLARES_METHOD** -> account_helpers.SyncController.SyncController.request (Runtime class dictionary)
- account_helpers.SyncController - **IMPORTS** -> future.moves.pickle (Runtime module namespace reference)
- account_helpers.SyncController - **IMPORTS** -> BigWorld (Runtime module namespace reference)