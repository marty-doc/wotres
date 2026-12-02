# gui.game_loading.state_machine.states.init_client.client_loading_stub

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/gui.game_loading.state_machine.states.init_client.client_loading_stub
- **Objects:** 19
- **Updated:** 2026-12-02 11:05:45

## Objects

### gui.game_loading.state_machine.states.init_client.client_loading_stub

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_loading/state_machine/states/init_client/client_loading_stub.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "BigWorld", 
    "ClientLoadingStubState", 
    "GameLoadingStates", 
    "ImageViewSettingsModel", 
    "MS_IN_SECOND", 
    "StaticSlideState", 
    "_logger", 
    "game_loading_bindings", 
    "loggers", 
    "safeCancelCallback", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.state_machine.states.init_client.client_loading_stub.ClientLoadingStubState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_Node__counter", 
    "_cancelMinDurationTimer", 
    "_fireMinimumDurationEvent", 
    "_minDurationTimerId", 
    "_onEntered", 
    "_onExited", 
    "clear"
  ], 
  "bases": [
    "gui.game_loading.state_machine.states.slide.StaticSlideState"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.state_machine.states.init_client.client_loading_stub.ClientLoadingStubState._cancelMinDurationTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.init_client.client_loading_stub.ClientLoadingStubState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### gui.game_loading.state_machine.states.init_client.client_loading_stub.ClientLoadingStubState._fireMinimumDurationEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.init_client.client_loading_stub.ClientLoadingStubState"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_loading.state_machine.states.init_client.client_loading_stub.ClientLoadingStubState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.init_client.client_loading_stub.ClientLoadingStubState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.state_machine.states.init_client.client_loading_stub.ClientLoadingStubState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.init_client.client_loading_stub.ClientLoadingStubState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.state_machine.states.init_client.client_loading_stub.ClientLoadingStubState.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.init_client.client_loading_stub.ClientLoadingStubState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.state_machine.states.init_client.client_loading_stub.GameLoadingStates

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

### gui.game_loading.state_machine.states.init_client.client_loading_stub.GameLoadingStates._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.init_client.client_loading_stub.GameLoadingStates"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.state_machine.states.init_client.client_loading_stub.ImageViewSettingsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ageRatingPath", 
    "contentState", 
    "info", 
    "minimalDuration", 
    "showSmallLogo", 
    "showVfx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.game_loading.state_machine.states.init_client.client_loading_stub.MS_IN_SECOND

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1000

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.state_machine.states.init_client.client_loading_stub.StaticSlideState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_image", 
    "_imageViewSettings", 
    "_images", 
    "_onEntered", 
    "_onExited", 
    "lastShownImage", 
    "setImage", 
    "timeLeft"
  ], 
  "bases": [
    "gui.game_loading.state_machine.states.base.BaseState"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.state_machine.states.init_client.client_loading_stub.StaticSlideState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.init_client.client_loading_stub.StaticSlideState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.state_machine.states.init_client.client_loading_stub.StaticSlideState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.init_client.client_loading_stub.StaticSlideState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.state_machine.states.init_client.client_loading_stub.StaticSlideState.lastShownImage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.state_machine.states.init_client.client_loading_stub.StaticSlideState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.state_machine.states.init_client.client_loading_stub.StaticSlideState.setImage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.init_client.client_loading_stub.StaticSlideState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.state_machine.states.init_client.client_loading_stub.StaticSlideState.timeLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.state_machine.states.init_client.client_loading_stub.StaticSlideState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.state_machine.states.init_client.client_loading_stub._logger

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

### gui.game_loading.state_machine.states.init_client.client_loading_stub.safeCancelCallback

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (callbackID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

## Relationships

- gui.game_loading.state_machine.states.init_client.client_loading_stub - **IMPORTS** -> gui.game_loading.loggers (Runtime module namespace reference)
- gui.game_loading.state_machine.states.init_client.client_loading_stub.StaticSlideState - **INHERITS** -> gui.game_loading.state_machine.states.base.BaseState (Runtime class __bases__)
- gui.game_loading.state_machine.states.init_client.client_loading_stub.StaticSlideState - **DECLARES_PROPERTY** -> gui.game_loading.state_machine.states.init_client.client_loading_stub.StaticSlideState.lastShownImage (Runtime property descriptor)
- gui.game_loading.state_machine.states.init_client.client_loading_stub.StaticSlideState - **DECLARES_PROPERTY** -> gui.game_loading.state_machine.states.init_client.client_loading_stub.StaticSlideState.timeLeft (Runtime property descriptor)
- gui.game_loading.state_machine.states.init_client.client_loading_stub.StaticSlideState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.init_client.client_loading_stub.StaticSlideState.setImage (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.client_loading_stub.StaticSlideState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.init_client.client_loading_stub.StaticSlideState._onExited (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.client_loading_stub.StaticSlideState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.init_client.client_loading_stub.StaticSlideState._onEntered (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.client_loading_stub - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.game_loading.state_machine.states.init_client.client_loading_stub.ClientLoadingStubState - **INHERITS** -> gui.game_loading.state_machine.states.slide.StaticSlideState (Runtime class __bases__)
- gui.game_loading.state_machine.states.init_client.client_loading_stub.ClientLoadingStubState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.init_client.client_loading_stub.ClientLoadingStubState.clear (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.client_loading_stub.ClientLoadingStubState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.init_client.client_loading_stub.ClientLoadingStubState._fireMinimumDurationEvent (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.client_loading_stub.ClientLoadingStubState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.init_client.client_loading_stub.ClientLoadingStubState._cancelMinDurationTimer (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.client_loading_stub.ClientLoadingStubState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.init_client.client_loading_stub.ClientLoadingStubState._onExited (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.client_loading_stub.ClientLoadingStubState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.init_client.client_loading_stub.ClientLoadingStubState._onEntered (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.client_loading_stub.ImageViewSettingsModel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_loading.state_machine.states.init_client.client_loading_stub - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_loading.state_machine.states.init_client.client_loading_stub - **IMPORTS** -> game_loading_bindings (Runtime module namespace reference)
- gui.game_loading.state_machine.states.init_client.client_loading_stub.GameLoadingStates - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- gui.game_loading.state_machine.states.init_client.client_loading_stub.GameLoadingStates - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_loading.state_machine.states.init_client.client_loading_stub.GameLoadingStates - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.init_client.client_loading_stub.GameLoadingStates._member_type_ (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.client_loading_stub - **IMPORTS** -> BigWorld (Runtime module namespace reference)