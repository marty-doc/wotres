# fun_random.gui.shared.events

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/fun_random.gui.shared.events
- **Objects:** 14
- **Updated:** 2026-12-02 10:59:52

## Objects

### fun_random.gui.shared.events

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/shared/events.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "EVENT_BUS_SCOPE", 
    "EventBridge", 
    "FunEventScope", 
    "FunEventType", 
    "FunSelectionEvent", 
    "FunSubModesEvent", 
    "HasCtxEvent", 
    "IntEnum", 
    "SharedEvent", 
    "absolute_import", 
    "g_eventBus", 
    "unique"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### fun_random.gui.shared.events.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### fun_random.gui.shared.events.EventBridge

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_EventBridge__event", 
    "_EventBridge__scope"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### fun_random.gui.shared.events.FunEventScope

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "DEFAULT", 
    "DESIRABLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### fun_random.gui.shared.events.FunEventScope._member_type_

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
  "owner_class": "fun_random.gui.shared.events.FunEventScope"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### fun_random.gui.shared.events.FunEventType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "PROGRESSION_TICK", 
    "PROGRESSION_UPDATE", 
    "SUB_SELECTION", 
    "SUB_SETTINGS", 
    "SUB_STATUS_TICK", 
    "SUB_STATUS_UPDATE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### fun_random.gui.shared.events.FunEventType._member_type_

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
  "owner_class": "fun_random.gui.shared.events.FunEventType"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### fun_random.gui.shared.events.FunSelectionEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### fun_random.gui.shared.events.FunSubModesEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface

### fun_random.gui.shared.events.HasCtxEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### fun_random.gui.shared.events.IntEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.int", 
    "enum.Enum"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### fun_random.gui.shared.events.IntEnum._member_type_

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
  "owner_class": "fun_random.gui.shared.events.IntEnum"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### fun_random.gui.shared.events.SharedEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### fun_random.gui.shared.events.unique

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (enumeration)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

## Relationships

- fun_random.gui.shared.events.FunSelectionEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- fun_random.gui.shared.events.EventBridge - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.shared.events.SharedEvent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.shared.events.FunSubModesEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- fun_random.gui.shared.events.FunEventType - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- fun_random.gui.shared.events.FunEventType - **DECLARES_METHOD** -> fun_random.gui.shared.events.FunEventType._member_type_ (Runtime class dictionary)
- fun_random.gui.shared.events.IntEnum - **INHERITS** -> __builtin__.int (Runtime class __bases__)
- fun_random.gui.shared.events.IntEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- fun_random.gui.shared.events.IntEnum - **DECLARES_METHOD** -> fun_random.gui.shared.events.IntEnum._member_type_ (Runtime class dictionary)
- fun_random.gui.shared.events.HasCtxEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- fun_random.gui.shared.events.FunEventScope - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- fun_random.gui.shared.events.FunEventScope - **DECLARES_METHOD** -> fun_random.gui.shared.events.FunEventScope._member_type_ (Runtime class dictionary)
- fun_random.gui.shared.events.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)