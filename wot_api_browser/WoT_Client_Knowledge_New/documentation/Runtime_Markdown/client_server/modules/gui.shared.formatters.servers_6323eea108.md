# gui.shared.formatters.servers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/gui.shared.formatters.servers
- **Objects:** 7
- **Updated:** 2026-12-02 11:16:29

## Objects

### gui.shared.formatters.servers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/formatters/servers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "HOST_AVAILABILITY", 
    "PING_STATUSES", 
    "R", 
    "_UNAVAILABLE_DATA_PLACEHOLDER", 
    "absolute_import", 
    "backport", 
    "formatPingStatus", 
    "icons", 
    "makePingStatusIcon", 
    "text_styles"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.formatters.servers.HOST_AVAILABILITY

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "IGNORED", 
    "NOT_AVAILABLE", 
    "NOT_RECOMMENDED", 
    "RECOMMENDED", 
    "REQUESTED", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.formatters.servers.PING_STATUSES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "NORM", 
    "REQUESTED", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.formatters.servers.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Resources and Configuration

### gui.shared.formatters.servers._UNAVAILABLE_DATA_PLACEHOLDER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

--

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.formatters.servers.formatPingStatus

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.formatters.servers.makePingStatusIcon

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.shared.formatters.servers.PING_STATUSES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.formatters.servers - **IMPORTS** -> gui.shared.formatters.icons (Runtime module namespace reference)
- gui.shared.formatters.servers.HOST_AVAILABILITY - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.formatters.servers - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.shared.formatters.servers - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)