# gui.platform.base.statuses.events_mgr

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.platform.base.statuses.events_mgr
- **Objects:** 11
- **Updated:** 2026-12-02 11:14:53

## Objects

### gui.platform.base.statuses.events_mgr

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/platform/base/statuses/events_mgr.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "DEFAULT_CONTEXT", 
    "Event", 
    "StatusEventsManager", 
    "StatusTypes", 
    "getWithContext", 
    "typing"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.platform.base.statuses.events_mgr.DEFAULT_CONTEXT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

<default_ctx>

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text, Platform and System Integration

### gui.platform.base.statuses.events_mgr.StatusEventsManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_get", 
    "clear", 
    "send", 
    "subscribe", 
    "unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.platform.base.statuses.events_mgr.StatusEventsManager._get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, context, statusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.statuses.events_mgr.StatusEventsManager"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.platform.base.statuses.events_mgr.StatusEventsManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.statuses.events_mgr.StatusEventsManager"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.platform.base.statuses.events_mgr.StatusEventsManager.send

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.statuses.events_mgr.StatusEventsManager"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.platform.base.statuses.events_mgr.StatusEventsManager.subscribe

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.statuses.events_mgr.StatusEventsManager"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.platform.base.statuses.events_mgr.StatusEventsManager.unsubscribe

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.statuses.events_mgr.StatusEventsManager"
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.platform.base.statuses.events_mgr.StatusTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "ADDED", 
    "ADD_NEEDED", 
    "CONFIRMATION_SENT", 
    "CONFIRMED", 
    "PROCESSING", 
    "UNDEFINED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### gui.platform.base.statuses.events_mgr.StatusTypes._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.statuses.events_mgr.StatusTypes"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text, Platform and System Integration

### gui.platform.base.statuses.events_mgr.getWithContext

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text, Platform and System Integration

## Relationships

- gui.platform.base.statuses.events_mgr.StatusTypes - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.platform.base.statuses.events_mgr.StatusTypes - **DECLARES_METHOD** -> gui.platform.base.statuses.events_mgr.StatusTypes._member_type_ (Runtime class dictionary)
- gui.platform.base.statuses.events_mgr.StatusEventsManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.platform.base.statuses.events_mgr.StatusEventsManager - **DECLARES_METHOD** -> gui.platform.base.statuses.events_mgr.StatusEventsManager.subscribe (Runtime class dictionary)
- gui.platform.base.statuses.events_mgr.StatusEventsManager - **DECLARES_METHOD** -> gui.platform.base.statuses.events_mgr.StatusEventsManager.unsubscribe (Runtime class dictionary)
- gui.platform.base.statuses.events_mgr.StatusEventsManager - **DECLARES_METHOD** -> gui.platform.base.statuses.events_mgr.StatusEventsManager.send (Runtime class dictionary)
- gui.platform.base.statuses.events_mgr.StatusEventsManager - **DECLARES_METHOD** -> gui.platform.base.statuses.events_mgr.StatusEventsManager._get (Runtime class dictionary)
- gui.platform.base.statuses.events_mgr.StatusEventsManager - **DECLARES_METHOD** -> gui.platform.base.statuses.events_mgr.StatusEventsManager.clear (Runtime class dictionary)
- gui.platform.base.statuses.events_mgr - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.platform.base.statuses.events_mgr - **IMPORTS** -> Event (Runtime module namespace reference)