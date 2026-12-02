# gui.game_loading.state_machine.states.init_client.logos_loading

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/gui.game_loading.state_machine.states.init_client.logos_loading
- **Objects:** 23
- **Updated:** 2026-12-02 11:05:46

## Objects

### gui.game_loading.state_machine.states.init_client.logos_loading

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_loading/state_machine/states/init_client/logos_loading.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BaseViewResourcesTickingState", 
    "GameLoadingStates", 
    "GameLoadingStatesEvents", 
    "LogosLoadingState", 
    "R", 
    "StateFlags", 
    "StringEvent", 
    "TickingMode", 
    "_logger", 
    "backport", 
    "game_loading_bindings", 
    "getFullClientVersion", 
    "loggers", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.state_machine.states.init_client.logos_loading.BaseViewResourcesTickingState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_beforeView", 
    "_minDurationEventTime", 
    "_onMinDurationTimeReached", 
    "_overriddenViewTime", 
    "_resources", 
    "_selectResource", 
    "_stop", 
    "_task", 
    "_view"
  ], 
  "bases": [
    "gui.game_loading.state_machine.states.base.BaseTickingState"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration, Equipment and Consumables, Timers and Scheduling

### gui.game_loading.state_machine.states.init_client.logos_loading.BaseViewResourcesTickingState._beforeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.init_client.logos_loading.BaseViewResourcesTickingState"
}

**Additional Topics:** User Interface, Resources and Configuration, Equipment and Consumables, Timers and Scheduling

### gui.game_loading.state_machine.states.init_client.logos_loading.BaseViewResourcesTickingState._onMinDurationTimeReached

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.init_client.logos_loading.BaseViewResourcesTickingState"
}

**Additional Topics:** User Interface, Resources and Configuration, Timers and Scheduling, Equipment and Consumables

### gui.game_loading.state_machine.states.init_client.logos_loading.BaseViewResourcesTickingState._selectResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.init_client.logos_loading.BaseViewResourcesTickingState"
}

**Additional Topics:** User Interface, Resources and Configuration, Equipment and Consumables, Timers and Scheduling

### gui.game_loading.state_machine.states.init_client.logos_loading.BaseViewResourcesTickingState._stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.init_client.logos_loading.BaseViewResourcesTickingState"
}

**Additional Topics:** User Interface, Resources and Configuration, Equipment and Consumables, Timers and Scheduling

### gui.game_loading.state_machine.states.init_client.logos_loading.BaseViewResourcesTickingState._task

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.init_client.logos_loading.BaseViewResourcesTickingState"
}

**Additional Topics:** User Interface, Resources and Configuration, Equipment and Consumables, Timers and Scheduling

### gui.game_loading.state_machine.states.init_client.logos_loading.BaseViewResourcesTickingState._view

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.init_client.logos_loading.BaseViewResourcesTickingState"
}

**Additional Topics:** User Interface, Resources and Configuration, Equipment and Consumables, Timers and Scheduling

### gui.game_loading.state_machine.states.init_client.logos_loading.GameLoadingStates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "CLIENT_INIT", 
    "CLIENT_INIT_LOADING", 
    "CLIENT_INIT_LOADING_PROGRESS", 
    "CLIENT_INIT_LOADING_SLIDE", 
    "CLIENT_INIT_LOADING_STATUS", 
    "CLIENT_INIT_LOADING_STUB", 
    "CLIENT_INIT_LOGOS", 
    "IDLE", 
    "LOGIN_SCREEN", 
    "PLAYER_LOADING", 
    "PLAYER_LOADING_PROGRESS", 
    "PLAYER_LOADING_SLIDE", 
    "PLAYER_LOADING_STATUS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.state_machine.states.init_client.logos_loading.GameLoadingStates._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.init_client.logos_loading.GameLoadingStates"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.state_machine.states.init_client.logos_loading.GameLoadingStatesEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "CLIENT_LOADING", 
    "IDLE", 
    "LOGIN_SCREEN", 
    "LOGOS_SHOWN", 
    "PLAYER_LOADING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_loading.state_machine.states.init_client.logos_loading.GameLoadingStatesEvents._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.init_client.logos_loading.GameLoadingStatesEvents"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_loading.state_machine.states.init_client.logos_loading.LogosLoadingState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_Node__counter", 
    "_ageRatingPath", 
    "_view", 
    "lastShownImage"
  ], 
  "bases": [
    "gui.game_loading.state_machine.states.base.BaseViewResourcesTickingState"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.state_machine.states.init_client.logos_loading.LogosLoadingState._view

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.init_client.logos_loading.LogosLoadingState"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.game_loading.state_machine.states.init_client.logos_loading.LogosLoadingState.lastShownImage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.state_machine.states.init_client.logos_loading.LogosLoadingState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.state_machine.states.init_client.logos_loading.R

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

### gui.game_loading.state_machine.states.init_client.logos_loading.StateFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "DEEP_HISTORY", 
    "FINAL", 
    "HISTORY", 
    "HISTORY_TYPE_MASK", 
    "INITIAL", 
    "MAX", 
    "PARALLEL", 
    "SHALLOW_HISTORY", 
    "SINGULAR", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.state_machine.states.init_client.logos_loading.StringEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_StringEvent__token", 
    "token"
  ], 
  "bases": [
    "frameworks_common.state_machine.events.StateEvent"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_loading.state_machine.states.init_client.logos_loading.StringEvent.token

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.state_machine.states.init_client.logos_loading.StringEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_loading.state_machine.states.init_client.logos_loading.TickingMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "BOTH", 
    "MANUAL", 
    "SELF_TICKING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.game_loading.state_machine.states.init_client.logos_loading.TickingMode._member_type_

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
  "owner_class": "gui.game_loading.state_machine.states.init_client.logos_loading.TickingMode"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### gui.game_loading.state_machine.states.init_client.logos_loading._logger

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

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.game_loading.state_machine.states.init_client.logos_loading.getFullClientVersion

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.game_loading.state_machine.states.init_client.logos_loading - **IMPORTS** -> gui.game_loading.loggers (Runtime module namespace reference)
- gui.game_loading.state_machine.states.init_client.logos_loading.GameLoadingStatesEvents - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- gui.game_loading.state_machine.states.init_client.logos_loading.GameLoadingStatesEvents - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_loading.state_machine.states.init_client.logos_loading.GameLoadingStatesEvents - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.init_client.logos_loading.GameLoadingStatesEvents._member_type_ (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.logos_loading.BaseViewResourcesTickingState - **INHERITS** -> gui.game_loading.state_machine.states.base.BaseTickingState (Runtime class __bases__)
- gui.game_loading.state_machine.states.init_client.logos_loading.BaseViewResourcesTickingState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.init_client.logos_loading.BaseViewResourcesTickingState._view (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.logos_loading.BaseViewResourcesTickingState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.init_client.logos_loading.BaseViewResourcesTickingState._beforeView (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.logos_loading.BaseViewResourcesTickingState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.init_client.logos_loading.BaseViewResourcesTickingState._selectResource (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.logos_loading.BaseViewResourcesTickingState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.init_client.logos_loading.BaseViewResourcesTickingState._stop (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.logos_loading.BaseViewResourcesTickingState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.init_client.logos_loading.BaseViewResourcesTickingState._onMinDurationTimeReached (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.logos_loading.BaseViewResourcesTickingState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.init_client.logos_loading.BaseViewResourcesTickingState._task (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.logos_loading - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.game_loading.state_machine.states.init_client.logos_loading.LogosLoadingState - **INHERITS** -> gui.game_loading.state_machine.states.base.BaseViewResourcesTickingState (Runtime class __bases__)
- gui.game_loading.state_machine.states.init_client.logos_loading.LogosLoadingState - **DECLARES_PROPERTY** -> gui.game_loading.state_machine.states.init_client.logos_loading.LogosLoadingState.lastShownImage (Runtime property descriptor)
- gui.game_loading.state_machine.states.init_client.logos_loading.LogosLoadingState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.init_client.logos_loading.LogosLoadingState._view (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.logos_loading - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_loading.state_machine.states.init_client.logos_loading - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.game_loading.state_machine.states.init_client.logos_loading - **IMPORTS** -> game_loading_bindings (Runtime module namespace reference)
- gui.game_loading.state_machine.states.init_client.logos_loading.GameLoadingStates - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- gui.game_loading.state_machine.states.init_client.logos_loading.GameLoadingStates - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_loading.state_machine.states.init_client.logos_loading.GameLoadingStates - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.init_client.logos_loading.GameLoadingStates._member_type_ (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.logos_loading.StringEvent - **INHERITS** -> frameworks_common.state_machine.events.StateEvent (Runtime class __bases__)
- gui.game_loading.state_machine.states.init_client.logos_loading.StringEvent - **DECLARES_PROPERTY** -> gui.game_loading.state_machine.states.init_client.logos_loading.StringEvent.token (Runtime property descriptor)
- gui.game_loading.state_machine.states.init_client.logos_loading.StateFlags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_loading.state_machine.states.init_client.logos_loading.TickingMode - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.game_loading.state_machine.states.init_client.logos_loading.TickingMode - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.init_client.logos_loading.TickingMode._member_type_ (Runtime class dictionary)