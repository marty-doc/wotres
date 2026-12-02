# gui.collection.loggers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.collection.loggers
- **Objects:** 4
- **Updated:** 2026-12-02 11:04:53

## Objects

### gui.collection.loggers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/collection/loggers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "getCdnCacheLogger", 
    "getLocalCacheLogger", 
    "getLogger", 
    "logging"
  ]
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.collection.loggers.getCdnCacheLogger

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.collection.loggers.getLocalCacheLogger

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.collection.loggers.getLogger

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (loggerName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Logging and Diagnostics

## Relationships

- gui.collection.loggers - **IMPORTS** -> logging (Runtime module namespace reference)