# gui.platform.base.settings

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.platform.base.settings
- **Objects:** 6
- **Updated:** 2026-12-02 11:14:53

## Objects

### gui.platform.base.settings

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/platform/base/settings.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ACCEPTED_HTTP_CODES", 
    "CONTENT_WAITING", 
    "POLLING_PERIOD", 
    "POLLING_REQUEST_TIMEOUT", 
    "REQUEST_TIMEOUT", 
    "SOLVE_POW_TIMEOUT", 
    "httplib"
  ]
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.platform.base.settings.CONTENT_WAITING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

loadContent

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.platform.base.settings.POLLING_PERIOD

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.platform.base.settings.POLLING_REQUEST_TIMEOUT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

15.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.settings.REQUEST_TIMEOUT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

30.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.platform.base.settings.SOLVE_POW_TIMEOUT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

15.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** User Interface, Platform and System Integration, Resources and Configuration, Timers and Scheduling

## Relationships

- gui.platform.base.settings - **IMPORTS** -> httplib (Runtime module namespace reference)