# gui.game_loading.state_machine.states.init_client

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/gui.game_loading.state_machine.states.init_client
- **Objects:** 33
- **Updated:** 2026-12-02 11:05:45

## Objects

### gui.game_loading.state_machine.states.init_client

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_loading/state_machine/states/init_client/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "BaseGroupTickingStates", 
    "ClientInitState", 
    "ClientLoadingSlideState", 
    "ClientLoadingState", 
    "ClientLoadingStubState", 
    "ClientLoadingTransition", 
    "GameLoadingStates", 
    "LogosLoadingState", 
    "LogosShownToClientLoadingStubTransition", 
    "LogosShownToClientLoadingTransition", 
    "StateFlags", 
    "_logger", 
    "client_loading", 
    "client_loading_stub", 
    "loggers", 
    "logos_loading", 
    "transitions", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.state_machine.states.init_client.BaseGroupTickingStates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "manualTick"
  ], 
  "bases": [
    "gui.game_loading.state_machine.states.base.BaseState"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### gui.game_loading.state_machine.states.init_client.BaseGroupTickingStates.manualTick

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.init_client.BaseGroupTickingStates"
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### gui.game_loading.state_machine.states.init_client.ClientInitState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_Node__counter", 
    "_clientLoadingState", 
    "_clientLoadingStubState", 
    "_logosLoadingState", 
    "addTransitionToGroupState", 
    "configure"
  ], 
  "bases": [
    "gui.game_loading.state_machine.states.base.BaseGroupTickingStates"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.state_machine.states.init_client.ClientInitState._clientLoadingState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.state_machine.states.init_client.ClientInitState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.state_machine.states.init_client.ClientInitState._clientLoadingStubState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.state_machine.states.init_client.ClientInitState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.state_machine.states.init_client.ClientInitState._logosLoadingState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.state_machine.states.init_client.ClientInitState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.state_machine.states.init_client.ClientInitState.addTransitionToGroupState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.init_client.ClientInitState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.state_machine.states.init_client.ClientInitState.configure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, preferences, logos, clientLoadingImages, milestonesSettings, clientLoadingProgressSetting, clientLoadingViewSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.init_client.ClientInitState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_loading.state_machine.states.init_client.ClientLoadingSlideState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_Node__counter"
  ], 
  "bases": [
    "gui.game_loading.state_machine.states.slide.SlideState"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.state_machine.states.init_client.ClientLoadingState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_Node__counter", 
    "_onEntered", 
    "configure", 
    "mainState"
  ], 
  "bases": [
    "gui.game_loading.state_machine.states.base.BaseGroupTickingStates"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.state_machine.states.init_client.ClientLoadingState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.init_client.ClientLoadingState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.state_machine.states.init_client.ClientLoadingState.configure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, preferences, images, milestonesSettings, progressSetting, viewSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.init_client.ClientLoadingState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_loading.state_machine.states.init_client.ClientLoadingState.mainState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.state_machine.states.init_client.ClientLoadingState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.state_machine.states.init_client.ClientLoadingStubState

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

### gui.game_loading.state_machine.states.init_client.ClientLoadingStubState._cancelMinDurationTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.init_client.ClientLoadingStubState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Timers and Scheduling

### gui.game_loading.state_machine.states.init_client.ClientLoadingStubState._fireMinimumDurationEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.init_client.ClientLoadingStubState"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_loading.state_machine.states.init_client.ClientLoadingStubState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.init_client.ClientLoadingStubState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.state_machine.states.init_client.ClientLoadingStubState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.init_client.ClientLoadingStubState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.state_machine.states.init_client.ClientLoadingStubState.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.init_client.ClientLoadingStubState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.state_machine.states.init_client.ClientLoadingTransition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_Node__counter"
  ], 
  "bases": [
    "frameworks_common.state_machine.transitions.StringEventTransition"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.state_machine.states.init_client.GameLoadingStates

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

### gui.game_loading.state_machine.states.init_client.GameLoadingStates._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.init_client.GameLoadingStates"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.state_machine.states.init_client.LogosLoadingState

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

### gui.game_loading.state_machine.states.init_client.LogosLoadingState._view

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.init_client.LogosLoadingState"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.game_loading.state_machine.states.init_client.LogosLoadingState.lastShownImage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.state_machine.states.init_client.LogosLoadingState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.state_machine.states.init_client.LogosShownToClientLoadingStubTransition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_Node__counter", 
    "_apply", 
    "_condition"
  ], 
  "bases": [
    "gui.game_loading.state_machine.states.transitions.SourceToSingleTargetTransition"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.state_machine.states.init_client.LogosShownToClientLoadingStubTransition._apply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, source, target)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.init_client.LogosShownToClientLoadingStubTransition"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.state_machine.states.init_client.LogosShownToClientLoadingStubTransition._condition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, machine)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.init_client.LogosShownToClientLoadingStubTransition"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.state_machine.states.init_client.LogosShownToClientLoadingTransition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_Node__counter", 
    "_condition"
  ], 
  "bases": [
    "gui.game_loading.state_machine.states.init_client.transitions.LogosShownToClientLoadingStubTransition"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.state_machine.states.init_client.LogosShownToClientLoadingTransition._condition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, machine)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.init_client.LogosShownToClientLoadingTransition"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.state_machine.states.init_client.StateFlags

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

### gui.game_loading.state_machine.states.init_client._logger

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

## Relationships

- gui.game_loading.state_machine.states.init_client - **IMPORTS** -> gui.game_loading.loggers (Runtime module namespace reference)
- gui.game_loading.state_machine.states.init_client.ClientLoadingStubState - **INHERITS** -> gui.game_loading.state_machine.states.slide.StaticSlideState (Runtime class __bases__)
- gui.game_loading.state_machine.states.init_client.ClientLoadingStubState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.init_client.ClientLoadingStubState.clear (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.ClientLoadingStubState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.init_client.ClientLoadingStubState._fireMinimumDurationEvent (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.ClientLoadingStubState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.init_client.ClientLoadingStubState._cancelMinDurationTimer (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.ClientLoadingStubState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.init_client.ClientLoadingStubState._onExited (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.ClientLoadingStubState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.init_client.ClientLoadingStubState._onEntered (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client - **IMPORTS** -> gui.game_loading.state_machine.states.init_client.transitions (Runtime module namespace reference)
- gui.game_loading.state_machine.states.init_client.LogosShownToClientLoadingStubTransition - **INHERITS** -> gui.game_loading.state_machine.states.transitions.SourceToSingleTargetTransition (Runtime class __bases__)
- gui.game_loading.state_machine.states.init_client.LogosShownToClientLoadingStubTransition - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.init_client.LogosShownToClientLoadingStubTransition._apply (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.LogosShownToClientLoadingStubTransition - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.init_client.LogosShownToClientLoadingStubTransition._condition (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client - **IMPORTS** -> gui.game_loading.state_machine.states.init_client.logos_loading (Runtime module namespace reference)
- gui.game_loading.state_machine.states.init_client.LogosShownToClientLoadingTransition - **INHERITS** -> gui.game_loading.state_machine.states.init_client.transitions.LogosShownToClientLoadingStubTransition (Runtime class __bases__)
- gui.game_loading.state_machine.states.init_client.LogosShownToClientLoadingTransition - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.init_client.LogosShownToClientLoadingTransition._condition (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client - **IMPORTS** -> gui.game_loading.state_machine.states.init_client.client_loading (Runtime module namespace reference)
- gui.game_loading.state_machine.states.init_client.LogosLoadingState - **INHERITS** -> gui.game_loading.state_machine.states.base.BaseViewResourcesTickingState (Runtime class __bases__)
- gui.game_loading.state_machine.states.init_client.LogosLoadingState - **DECLARES_PROPERTY** -> gui.game_loading.state_machine.states.init_client.LogosLoadingState.lastShownImage (Runtime property descriptor)
- gui.game_loading.state_machine.states.init_client.LogosLoadingState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.init_client.LogosLoadingState._view (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client - **IMPORTS** -> gui.game_loading.state_machine.states.init_client.client_loading_stub (Runtime module namespace reference)
- gui.game_loading.state_machine.states.init_client.ClientLoadingSlideState - **INHERITS** -> gui.game_loading.state_machine.states.slide.SlideState (Runtime class __bases__)
- gui.game_loading.state_machine.states.init_client.ClientLoadingState - **INHERITS** -> gui.game_loading.state_machine.states.base.BaseGroupTickingStates (Runtime class __bases__)
- gui.game_loading.state_machine.states.init_client.ClientLoadingState - **DECLARES_PROPERTY** -> gui.game_loading.state_machine.states.init_client.ClientLoadingState.mainState (Runtime property descriptor)
- gui.game_loading.state_machine.states.init_client.ClientLoadingState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.init_client.ClientLoadingState.configure (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.ClientLoadingState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.init_client.ClientLoadingState._onEntered (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.BaseGroupTickingStates - **INHERITS** -> gui.game_loading.state_machine.states.base.BaseState (Runtime class __bases__)
- gui.game_loading.state_machine.states.init_client.BaseGroupTickingStates - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.init_client.BaseGroupTickingStates.manualTick (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.game_loading.state_machine.states.init_client.ClientInitState - **INHERITS** -> gui.game_loading.state_machine.states.base.BaseGroupTickingStates (Runtime class __bases__)
- gui.game_loading.state_machine.states.init_client.ClientInitState - **DECLARES_PROPERTY** -> gui.game_loading.state_machine.states.init_client.ClientInitState._logosLoadingState (Runtime property descriptor)
- gui.game_loading.state_machine.states.init_client.ClientInitState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.init_client.ClientInitState.configure (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.ClientInitState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.init_client.ClientInitState.addTransitionToGroupState (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client.ClientInitState - **DECLARES_PROPERTY** -> gui.game_loading.state_machine.states.init_client.ClientInitState._clientLoadingStubState (Runtime property descriptor)
- gui.game_loading.state_machine.states.init_client.ClientInitState - **DECLARES_PROPERTY** -> gui.game_loading.state_machine.states.init_client.ClientInitState._clientLoadingState (Runtime property descriptor)
- gui.game_loading.state_machine.states.init_client.GameLoadingStates - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- gui.game_loading.state_machine.states.init_client.GameLoadingStates - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_loading.state_machine.states.init_client.GameLoadingStates - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.init_client.GameLoadingStates._member_type_ (Runtime class dictionary)
- gui.game_loading.state_machine.states.init_client - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_loading.state_machine.states.init_client.StateFlags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_loading.state_machine.states.init_client.ClientLoadingTransition - **INHERITS** -> frameworks_common.state_machine.transitions.StringEventTransition (Runtime class __bases__)