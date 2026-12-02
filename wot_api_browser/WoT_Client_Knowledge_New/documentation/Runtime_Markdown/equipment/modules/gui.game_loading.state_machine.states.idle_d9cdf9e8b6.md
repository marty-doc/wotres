# gui.game_loading.state_machine.states.idle

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.game_loading.state_machine.states.idle
- **Objects:** 16
- **Updated:** 2026-12-02 11:05:45

## Objects

### gui.game_loading.state_machine.states.idle

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_loading/state_machine/states/idle.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BaseState", 
    "GameLoadingStates", 
    "IdleState", 
    "LOADING_VIEW_FADE_OUT_DURATION", 
    "StateFlags", 
    "_logger", 
    "game_loading_bindings", 
    "loggers"
  ]
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.idle.BaseState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_onEntered", 
    "_onExited", 
    "_releaseWaiting", 
    "_resetWaiting", 
    "_waiting", 
    "clear", 
    "initWaiting", 
    "wait"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.State"
  ]
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.idle.BaseState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.idle.BaseState"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.idle.BaseState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.idle.BaseState"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.idle.BaseState._releaseWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.idle.BaseState"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.idle.BaseState._resetWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.idle.BaseState"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.idle.BaseState.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.idle.BaseState"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.idle.BaseState.initWaiting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.idle.BaseState"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.idle.BaseState.wait

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.idle.BaseState"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.idle.GameLoadingStates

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

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.idle.GameLoadingStates._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.idle.GameLoadingStates"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.idle.IdleState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_Node__counter", 
    "_onEntered"
  ], 
  "bases": [
    "gui.game_loading.state_machine.states.base.BaseState"
  ]
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.idle.IdleState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.idle.IdleState"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.idle.LOADING_VIEW_FADE_OUT_DURATION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.idle.StateFlags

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

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.idle._logger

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

**Additional Topics:** User Interface, Logging and Diagnostics

## Relationships

- gui.game_loading.state_machine.states.idle - **IMPORTS** -> gui.game_loading.loggers (Runtime module namespace reference)
- gui.game_loading.state_machine.states.idle - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_loading.state_machine.states.idle.IdleState - **INHERITS** -> gui.game_loading.state_machine.states.base.BaseState (Runtime class __bases__)
- gui.game_loading.state_machine.states.idle.IdleState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.idle.IdleState._onEntered (Runtime class dictionary)
- gui.game_loading.state_machine.states.idle - **IMPORTS** -> game_loading_bindings (Runtime module namespace reference)
- gui.game_loading.state_machine.states.idle.GameLoadingStates - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- gui.game_loading.state_machine.states.idle.GameLoadingStates - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_loading.state_machine.states.idle.GameLoadingStates - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.idle.GameLoadingStates._member_type_ (Runtime class dictionary)
- gui.game_loading.state_machine.states.idle.BaseState - **INHERITS** -> frameworks_common.state_machine.states.State (Runtime class __bases__)
- gui.game_loading.state_machine.states.idle.BaseState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.idle.BaseState.initWaiting (Runtime class dictionary)
- gui.game_loading.state_machine.states.idle.BaseState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.idle.BaseState._releaseWaiting (Runtime class dictionary)
- gui.game_loading.state_machine.states.idle.BaseState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.idle.BaseState._resetWaiting (Runtime class dictionary)
- gui.game_loading.state_machine.states.idle.BaseState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.idle.BaseState.clear (Runtime class dictionary)
- gui.game_loading.state_machine.states.idle.BaseState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.idle.BaseState._onExited (Runtime class dictionary)
- gui.game_loading.state_machine.states.idle.BaseState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.idle.BaseState.wait (Runtime class dictionary)
- gui.game_loading.state_machine.states.idle.BaseState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.idle.BaseState._onEntered (Runtime class dictionary)
- gui.game_loading.state_machine.states.idle.StateFlags - **INHERITS** -> __builtin__.object (Runtime class __bases__)