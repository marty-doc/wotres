# gui.game_loading.state_machine.states.transitions

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.game_loading.state_machine.states.transitions
- **Objects:** 24
- **Updated:** 2026-12-02 11:05:46

## Objects

### gui.game_loading.state_machine.states.transitions

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_loading/state_machine/states/transitions.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ClientInitToPlayerLoadingTransition", 
    "GameLoadingStatesEvents", 
    "IdleTransition", 
    "LocalSlideModel", 
    "LoginScreenToPlayerLoadingTransition", 
    "LoginScreenTransition", 
    "LoginScreenTransitionWithLastShownImage", 
    "PlayerLoadingTransition", 
    "PlayerLoadingTransitionWithLastShownImage", 
    "SourceToSingleTargetTransition", 
    "StringEventTransition", 
    "_logger", 
    "loggers", 
    "typing"
  ]
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.transitions.ClientInitToPlayerLoadingTransition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_Node__counter", 
    "_getMinShowTime"
  ], 
  "bases": [
    "gui.game_loading.state_machine.states.transitions.PlayerLoadingTransitionWithLastShownImage"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.game_loading.state_machine.states.transitions.ClientInitToPlayerLoadingTransition._getMinShowTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, source, image)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.transitions.ClientInitToPlayerLoadingTransition"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.game_loading.state_machine.states.transitions.GameLoadingStatesEvents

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

**Additional Topics:** Events and Handlers, User Interface

### gui.game_loading.state_machine.states.transitions.GameLoadingStatesEvents._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.transitions.GameLoadingStatesEvents"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_loading.state_machine.states.transitions.IdleTransition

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

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.transitions.LocalSlideModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_historyKey", 
    "historyKey", 
    "isDownloaded"
  ], 
  "bases": [
    "gui.game_loading.resources.models.LocalImageModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.game_loading.state_machine.states.transitions.LocalSlideModel.historyKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.state_machine.states.transitions.LocalSlideModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.game_loading.state_machine.states.transitions.LocalSlideModel.isDownloaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.transitions.LocalSlideModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.game_loading.state_machine.states.transitions.LoginScreenToPlayerLoadingTransition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_Node__counter", 
    "_getMinShowTime"
  ], 
  "bases": [
    "gui.game_loading.state_machine.states.transitions.PlayerLoadingTransitionWithLastShownImage"
  ]
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.transitions.LoginScreenToPlayerLoadingTransition._getMinShowTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, source, image)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.transitions.LoginScreenToPlayerLoadingTransition"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.transitions.LoginScreenTransition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_Node__counter"
  ], 
  "bases": [
    "gui.game_loading.state_machine.states.transitions.SourceToSingleTargetTransition"
  ]
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.transitions.LoginScreenTransitionWithLastShownImage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_Node__counter", 
    "_apply"
  ], 
  "bases": [
    "gui.game_loading.state_machine.states.transitions.LoginScreenTransition"
  ]
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.transitions.LoginScreenTransitionWithLastShownImage._apply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, source, target)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.transitions.LoginScreenTransitionWithLastShownImage"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.transitions.PlayerLoadingTransition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_Node__counter"
  ], 
  "bases": [
    "gui.game_loading.state_machine.states.transitions.SourceToSingleTargetTransition"
  ]
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.transitions.PlayerLoadingTransitionWithLastShownImage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_apply", 
    "_getMinShowTime"
  ], 
  "bases": [
    "gui.game_loading.state_machine.states.transitions.PlayerLoadingTransition"
  ]
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.transitions.PlayerLoadingTransitionWithLastShownImage._apply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, source, target)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.transitions.PlayerLoadingTransitionWithLastShownImage"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.transitions.PlayerLoadingTransitionWithLastShownImage._getMinShowTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, source, image)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.transitions.PlayerLoadingTransitionWithLastShownImage"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.transitions.SourceToSingleTargetTransition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_apply", 
    "execute"
  ], 
  "bases": [
    "frameworks_common.state_machine.transitions.StringEventTransition"
  ]
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.transitions.SourceToSingleTargetTransition._apply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, source, target)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.transitions.SourceToSingleTargetTransition"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.transitions.SourceToSingleTargetTransition.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.transitions.SourceToSingleTargetTransition"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.states.transitions.StringEventTransition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_Node__counter", 
    "_StringEventTransition__token", 
    "execute"
  ], 
  "bases": [
    "frameworks_common.state_machine.transitions.BaseTransition"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_loading.state_machine.states.transitions.StringEventTransition.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.transitions.StringEventTransition"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_loading.state_machine.states.transitions._logger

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

- gui.game_loading.state_machine.states.transitions - **IMPORTS** -> gui.game_loading.loggers (Runtime module namespace reference)
- gui.game_loading.state_machine.states.transitions.StringEventTransition - **INHERITS** -> frameworks_common.state_machine.transitions.BaseTransition (Runtime class __bases__)
- gui.game_loading.state_machine.states.transitions.StringEventTransition - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.transitions.StringEventTransition.execute (Runtime class dictionary)
- gui.game_loading.state_machine.states.transitions.LoginScreenTransitionWithLastShownImage - **INHERITS** -> gui.game_loading.state_machine.states.transitions.LoginScreenTransition (Runtime class __bases__)
- gui.game_loading.state_machine.states.transitions.LoginScreenTransitionWithLastShownImage - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.transitions.LoginScreenTransitionWithLastShownImage._apply (Runtime class dictionary)
- gui.game_loading.state_machine.states.transitions.SourceToSingleTargetTransition - **INHERITS** -> frameworks_common.state_machine.transitions.StringEventTransition (Runtime class __bases__)
- gui.game_loading.state_machine.states.transitions.SourceToSingleTargetTransition - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.transitions.SourceToSingleTargetTransition.execute (Runtime class dictionary)
- gui.game_loading.state_machine.states.transitions.SourceToSingleTargetTransition - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.transitions.SourceToSingleTargetTransition._apply (Runtime class dictionary)
- gui.game_loading.state_machine.states.transitions.PlayerLoadingTransitionWithLastShownImage - **INHERITS** -> gui.game_loading.state_machine.states.transitions.PlayerLoadingTransition (Runtime class __bases__)
- gui.game_loading.state_machine.states.transitions.PlayerLoadingTransitionWithLastShownImage - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.transitions.PlayerLoadingTransitionWithLastShownImage._apply (Runtime class dictionary)
- gui.game_loading.state_machine.states.transitions.PlayerLoadingTransitionWithLastShownImage - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.transitions.PlayerLoadingTransitionWithLastShownImage._getMinShowTime (Runtime class dictionary)
- gui.game_loading.state_machine.states.transitions - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_loading.state_machine.states.transitions.LocalSlideModel - **INHERITS** -> gui.game_loading.resources.models.LocalImageModel (Runtime class __bases__)
- gui.game_loading.state_machine.states.transitions.LocalSlideModel - **DECLARES_PROPERTY** -> gui.game_loading.state_machine.states.transitions.LocalSlideModel.historyKey (Runtime property descriptor)
- gui.game_loading.state_machine.states.transitions.LocalSlideModel - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.transitions.LocalSlideModel.isDownloaded (Runtime class dictionary)
- gui.game_loading.state_machine.states.transitions.PlayerLoadingTransition - **INHERITS** -> gui.game_loading.state_machine.states.transitions.SourceToSingleTargetTransition (Runtime class __bases__)
- gui.game_loading.state_machine.states.transitions.LoginScreenToPlayerLoadingTransition - **INHERITS** -> gui.game_loading.state_machine.states.transitions.PlayerLoadingTransitionWithLastShownImage (Runtime class __bases__)
- gui.game_loading.state_machine.states.transitions.LoginScreenToPlayerLoadingTransition - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.transitions.LoginScreenToPlayerLoadingTransition._getMinShowTime (Runtime class dictionary)
- gui.game_loading.state_machine.states.transitions.IdleTransition - **INHERITS** -> frameworks_common.state_machine.transitions.StringEventTransition (Runtime class __bases__)
- gui.game_loading.state_machine.states.transitions.ClientInitToPlayerLoadingTransition - **INHERITS** -> gui.game_loading.state_machine.states.transitions.PlayerLoadingTransitionWithLastShownImage (Runtime class __bases__)
- gui.game_loading.state_machine.states.transitions.ClientInitToPlayerLoadingTransition - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.transitions.ClientInitToPlayerLoadingTransition._getMinShowTime (Runtime class dictionary)
- gui.game_loading.state_machine.states.transitions - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.game_loading.state_machine.states.transitions.GameLoadingStatesEvents - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- gui.game_loading.state_machine.states.transitions.GameLoadingStatesEvents - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_loading.state_machine.states.transitions.GameLoadingStatesEvents - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.transitions.GameLoadingStatesEvents._member_type_ (Runtime class dictionary)
- gui.game_loading.state_machine.states.transitions.LoginScreenTransition - **INHERITS** -> gui.game_loading.state_machine.states.transitions.SourceToSingleTargetTransition (Runtime class __bases__)