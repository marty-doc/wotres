# gui.game_loading.state_machine.machine

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.game_loading.state_machine.machine
- **Objects:** 103
- **Updated:** 2026-12-02 11:05:43

## Objects

### gui.game_loading.state_machine.machine

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_loading/state_machine/machine.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "BaseGroupTickingStates", 
    "BaseTickingState", 
    "CdnImagesResources", 
    "ClientInitState", 
    "ClientInitToPlayerLoadingTransition", 
    "DEFAULT_WAITING_TIMEOUT", 
    "GameLoadingStateMachine", 
    "GameLoadingStates", 
    "GameLoadingStatesEvents", 
    "IdleState", 
    "IdleTransition", 
    "LoadingTypes", 
    "LocalResources", 
    "LoginScreenState", 
    "LoginScreenToPlayerLoadingTransition", 
    "LoginScreenTransition", 
    "LoginScreenTransitionWithLastShownImage", 
    "PlayerLoadingState", 
    "PlayerLoadingTransition", 
    "StateMachine", 
    "StringEvent", 
    "_ifNotRunning", 
    "_logger", 
    "loggers", 
    "typing", 
    "wg_async", 
    "wraps"
  ]
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.machine.BaseGroupTickingStates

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

**Additional Topics:** User Interface, Timers and Scheduling

### gui.game_loading.state_machine.machine.BaseGroupTickingStates.manualTick

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.machine.BaseGroupTickingStates"
}

**Additional Topics:** User Interface, Timers and Scheduling

### gui.game_loading.state_machine.machine.BaseTickingState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_isSelfTicking", 
    "_nextTickTime", 
    "_onCompleteEvent", 
    "_onEntered", 
    "_onExited", 
    "_runSelfTick", 
    "_runTick", 
    "_start", 
    "_startTicker", 
    "_stepNumber", 
    "_stop", 
    "_stopTicker", 
    "_stopped", 
    "_task", 
    "_ticker", 
    "_tickingMode", 
    "clear", 
    "manualTick", 
    "timeLeft"
  ], 
  "bases": [
    "gui.game_loading.state_machine.states.base.BaseState"
  ]
}

**Additional Topics:** User Interface, Timers and Scheduling

### gui.game_loading.state_machine.machine.BaseTickingState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.machine.BaseTickingState"
}

**Additional Topics:** User Interface, Timers and Scheduling

### gui.game_loading.state_machine.machine.BaseTickingState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.machine.BaseTickingState"
}

**Additional Topics:** User Interface, Timers and Scheduling

### gui.game_loading.state_machine.machine.BaseTickingState._runSelfTick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.machine.BaseTickingState"
}

**Additional Topics:** User Interface, Timers and Scheduling

### gui.game_loading.state_machine.machine.BaseTickingState._runTick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.machine.BaseTickingState"
}

**Additional Topics:** User Interface, Timers and Scheduling

### gui.game_loading.state_machine.machine.BaseTickingState._start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.machine.BaseTickingState"
}

**Additional Topics:** User Interface, Timers and Scheduling

### gui.game_loading.state_machine.machine.BaseTickingState._startTicker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, delay)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.machine.BaseTickingState"
}

**Additional Topics:** User Interface, Timers and Scheduling

### gui.game_loading.state_machine.machine.BaseTickingState._stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.machine.BaseTickingState"
}

**Additional Topics:** User Interface, Timers and Scheduling

### gui.game_loading.state_machine.machine.BaseTickingState._stopTicker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.machine.BaseTickingState"
}

**Additional Topics:** User Interface, Timers and Scheduling

### gui.game_loading.state_machine.machine.BaseTickingState._task

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.machine.BaseTickingState"
}

**Additional Topics:** User Interface, Timers and Scheduling

### gui.game_loading.state_machine.machine.BaseTickingState.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.machine.BaseTickingState"
}

**Additional Topics:** User Interface, Timers and Scheduling

### gui.game_loading.state_machine.machine.BaseTickingState.manualTick

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.machine.BaseTickingState"
}

**Additional Topics:** User Interface, Timers and Scheduling

### gui.game_loading.state_machine.machine.BaseTickingState.timeLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.state_machine.machine.BaseTickingState"
}

**Additional Topics:** User Interface, Timers and Scheduling

### gui.game_loading.state_machine.machine.CdnImagesResources

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_cdnCacheMgr", 
    "destroy", 
    "get", 
    "onConnected", 
    "onDisconnected"
  ], 
  "bases": [
    "gui.game_loading.resources.base.BaseResources"
  ]
}

**Additional Topics:** Resources and Configuration, User Interface

### gui.game_loading.state_machine.machine.CdnImagesResources.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.machine.CdnImagesResources"
}

**Additional Topics:** Resources and Configuration, Damage and Destruction, User Interface

### gui.game_loading.state_machine.machine.CdnImagesResources.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.machine.CdnImagesResources"
}

**Additional Topics:** Resources and Configuration, User Interface

### gui.game_loading.state_machine.machine.CdnImagesResources.onConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.machine.CdnImagesResources"
}

**Additional Topics:** Resources and Configuration, User Interface

### gui.game_loading.state_machine.machine.CdnImagesResources.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.machine.CdnImagesResources"
}

**Additional Topics:** Resources and Configuration, User Interface

### gui.game_loading.state_machine.machine.ClientInitState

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

**Additional Topics:** Client-Server Communication, User Interface

### gui.game_loading.state_machine.machine.ClientInitState._clientLoadingState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.state_machine.machine.ClientInitState"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.game_loading.state_machine.machine.ClientInitState._clientLoadingStubState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.state_machine.machine.ClientInitState"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.game_loading.state_machine.machine.ClientInitState._logosLoadingState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.state_machine.machine.ClientInitState"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.game_loading.state_machine.machine.ClientInitState.addTransitionToGroupState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.machine.ClientInitState"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.game_loading.state_machine.machine.ClientInitState.configure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, preferences, logos, clientLoadingImages, milestonesSettings, clientLoadingProgressSetting, clientLoadingViewSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.machine.ClientInitState"
}

**Additional Topics:** Client-Server Communication, User Interface, Resources and Configuration

### gui.game_loading.state_machine.machine.ClientInitToPlayerLoadingTransition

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

### gui.game_loading.state_machine.machine.ClientInitToPlayerLoadingTransition._getMinShowTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, source, image)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.machine.ClientInitToPlayerLoadingTransition"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.game_loading.state_machine.machine.DEFAULT_WAITING_TIMEOUT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** User Interface, Timers and Scheduling

### gui.game_loading.state_machine.machine.GameLoadingStateMachine

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_Node__counter", 
    "_cdnImages", 
    "_isGameLoadingComplete", 
    "_logos", 
    "configure", 
    "idle", 
    "isGameLoadingComplete", 
    "isLoading", 
    "loginScreen", 
    "onConnected", 
    "onDisconnected", 
    "playerLoading", 
    "post", 
    "setGameLoadingComplete", 
    "stop", 
    "tick", 
    "wait"
  ], 
  "bases": [
    "frameworks_common.state_machine.machine.StateMachine"
  ]
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.machine.GameLoadingStateMachine.configure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, preferences, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.machine.GameLoadingStateMachine"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.game_loading.state_machine.machine.GameLoadingStateMachine.idle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.machine.GameLoadingStateMachine"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.machine.GameLoadingStateMachine.isGameLoadingComplete

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.state_machine.machine.GameLoadingStateMachine"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.machine.GameLoadingStateMachine.isLoading

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.state_machine.machine.GameLoadingStateMachine"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.machine.GameLoadingStateMachine.loginScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.machine.GameLoadingStateMachine"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.machine.GameLoadingStateMachine.onConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.machine.GameLoadingStateMachine"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.machine.GameLoadingStateMachine.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.machine.GameLoadingStateMachine"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.machine.GameLoadingStateMachine.playerLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.machine.GameLoadingStateMachine"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.machine.GameLoadingStateMachine.post

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.machine.GameLoadingStateMachine"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.machine.GameLoadingStateMachine.setGameLoadingComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.machine.GameLoadingStateMachine"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.machine.GameLoadingStateMachine.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.machine.GameLoadingStateMachine"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.machine.GameLoadingStateMachine.tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.machine.GameLoadingStateMachine"
}

**Additional Topics:** User Interface, Timers and Scheduling

### gui.game_loading.state_machine.machine.GameLoadingStateMachine.wait

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.machine.GameLoadingStateMachine"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.machine.GameLoadingStates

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

### gui.game_loading.state_machine.machine.GameLoadingStates._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.machine.GameLoadingStates"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.machine.GameLoadingStatesEvents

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

### gui.game_loading.state_machine.machine.GameLoadingStatesEvents._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.machine.GameLoadingStatesEvents"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_loading.state_machine.machine.IdleState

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

### gui.game_loading.state_machine.machine.IdleState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.machine.IdleState"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.machine.IdleTransition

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

### gui.game_loading.state_machine.machine.LoadingTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "CLIENT", 
    "PLAYER", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "gui.game_loading.resources.consts.EnumWithValues"
  ]
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.machine.LoadingTypes._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.machine.LoadingTypes"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.machine.LocalResources

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_createIterator", 
    "_cycle", 
    "_iterator", 
    "_source", 
    "destroy", 
    "get", 
    "reset"
  ], 
  "bases": [
    "gui.game_loading.resources.base.BaseResources"
  ]
}

**Additional Topics:** Resources and Configuration, User Interface

### gui.game_loading.state_machine.machine.LocalResources._createIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.machine.LocalResources"
}

**Additional Topics:** Resources and Configuration, User Interface

### gui.game_loading.state_machine.machine.LocalResources.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.machine.LocalResources"
}

**Additional Topics:** Resources and Configuration, Damage and Destruction, User Interface

### gui.game_loading.state_machine.machine.LocalResources.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.machine.LocalResources"
}

**Additional Topics:** Resources and Configuration, User Interface

### gui.game_loading.state_machine.machine.LocalResources.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.machine.LocalResources"
}

**Additional Topics:** Resources and Configuration, User Interface

### gui.game_loading.state_machine.machine.LoginScreenState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_Node__counter", 
    "_nextSlideDuration", 
    "_onEntered", 
    "nextSlideDuration"
  ], 
  "bases": [
    "gui.game_loading.state_machine.states.slide.StaticSlideState"
  ]
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.machine.LoginScreenState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.machine.LoginScreenState"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.machine.LoginScreenState.nextSlideDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.state_machine.machine.LoginScreenState"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.machine.LoginScreenToPlayerLoadingTransition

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

### gui.game_loading.state_machine.machine.LoginScreenToPlayerLoadingTransition._getMinShowTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, source, image)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.machine.LoginScreenToPlayerLoadingTransition"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.machine.LoginScreenTransition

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

### gui.game_loading.state_machine.machine.LoginScreenTransitionWithLastShownImage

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

### gui.game_loading.state_machine.machine.LoginScreenTransitionWithLastShownImage._apply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, source, target)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.machine.LoginScreenTransitionWithLastShownImage"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.machine.PlayerLoadingState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_Node__counter", 
    "_onEntered", 
    "configure", 
    "mainState", 
    "progressState", 
    "setRetainMilestones", 
    "statusTextState"
  ], 
  "bases": [
    "gui.game_loading.state_machine.states.base.BaseGroupTickingStates"
  ]
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.machine.PlayerLoadingState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.machine.PlayerLoadingState"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.machine.PlayerLoadingState.configure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, preferences, images, progressSetting, milestonesSettings, viewSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.machine.PlayerLoadingState"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.game_loading.state_machine.machine.PlayerLoadingState.mainState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.state_machine.machine.PlayerLoadingState"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.machine.PlayerLoadingState.progressState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.state_machine.machine.PlayerLoadingState"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.machine.PlayerLoadingState.setRetainMilestones

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.machine.PlayerLoadingState"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.machine.PlayerLoadingState.statusTextState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.state_machine.machine.PlayerLoadingState"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_loading.state_machine.machine.PlayerLoadingTransition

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

### gui.game_loading.state_machine.machine.StateMachine

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "_StateMachine__acollect", 
    "_StateMachine__collect", 
    "_StateMachine__dcollect", 
    "_StateMachine__enter", 
    "_StateMachine__execute", 
    "_StateMachine__exit", 
    "_StateMachine__history", 
    "_StateMachine__isRunning", 
    "_StateMachine__notify", 
    "_StateMachine__observers", 
    "_StateMachine__pcollect", 
    "_StateMachine__restore", 
    "_StateMachine__select", 
    "_StateMachine__tick", 
    "_entered", 
    "_process", 
    "addState", 
    "connect", 
    "disconnect", 
    "getStateByID", 
    "isMachine", 
    "isRunning", 
    "isStateEntered", 
    "post", 
    "removeState", 
    "start", 
    "stop"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.State"
  ]
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.machine.StateMachine._StateMachine__acollect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, root, accumulation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.machine.StateMachine"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.machine.StateMachine._StateMachine__collect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transition, accumulation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.machine.StateMachine"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.machine.StateMachine._StateMachine__dcollect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, accumulation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.machine.StateMachine"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.machine.StateMachine._StateMachine__enter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transitions, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.machine.StateMachine"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.machine.StateMachine._StateMachine__execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, states, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.machine.StateMachine"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.machine.StateMachine._StateMachine__exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transitions)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.machine.StateMachine"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.machine.StateMachine._StateMachine__notify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, states, flag, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.machine.StateMachine"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_loading.state_machine.machine.StateMachine._StateMachine__pcollect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, accumulation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.machine.StateMachine"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.machine.StateMachine._StateMachine__restore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, history, accumulation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.machine.StateMachine"
}

**Additional Topics:** User Interface, Store and Purchases

### gui.game_loading.state_machine.machine.StateMachine._StateMachine__select

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.machine.StateMachine"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.machine.StateMachine._StateMachine__tick

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.machine.StateMachine"
}

**Additional Topics:** User Interface, Timers and Scheduling

### gui.game_loading.state_machine.machine.StateMachine._process

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transitions, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.machine.StateMachine"
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.game_loading.state_machine.machine.StateMachine.addState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.machine.StateMachine"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.machine.StateMachine.connect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, observer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.machine.StateMachine"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.machine.StateMachine.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, observer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.machine.StateMachine"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.machine.StateMachine.getStateByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.machine.StateMachine"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.machine.StateMachine.isMachine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.machine.StateMachine"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.machine.StateMachine.isRunning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.machine.StateMachine"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.machine.StateMachine.isStateEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.machine.StateMachine"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.machine.StateMachine.post

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.machine.StateMachine"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.machine.StateMachine.removeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.machine.StateMachine"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.machine.StateMachine.start

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.machine.StateMachine"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.machine.StateMachine.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.machine.StateMachine"
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.machine.StringEvent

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

**Additional Topics:** Events and Handlers, User Interface

### gui.game_loading.state_machine.machine.StringEvent.token

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.state_machine.machine.StringEvent"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_loading.state_machine.machine._ifNotRunning

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (result=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.game_loading.state_machine.machine._logger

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

### gui.game_loading.state_machine.machine.wraps

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.game_loading.state_machine.machine - **IMPORTS** -> gui.game_loading.loggers (Runtime module namespace reference)
- gui.game_loading.state_machine.machine.BaseTickingState - **INHERITS** -> gui.game_loading.state_machine.states.base.BaseState (Runtime class __bases__)
- gui.game_loading.state_machine.machine.BaseTickingState - **DECLARES_PROPERTY** -> gui.game_loading.state_machine.machine.BaseTickingState.timeLeft (Runtime property descriptor)
- gui.game_loading.state_machine.machine.BaseTickingState - **DECLARES_METHOD** -> gui.game_loading.state_machine.machine.BaseTickingState._stop (Runtime class dictionary)
- gui.game_loading.state_machine.machine.BaseTickingState - **DECLARES_METHOD** -> gui.game_loading.state_machine.machine.BaseTickingState._stopTicker (Runtime class dictionary)
- gui.game_loading.state_machine.machine.BaseTickingState - **DECLARES_METHOD** -> gui.game_loading.state_machine.machine.BaseTickingState._runSelfTick (Runtime class dictionary)
- gui.game_loading.state_machine.machine.BaseTickingState - **DECLARES_METHOD** -> gui.game_loading.state_machine.machine.BaseTickingState.manualTick (Runtime class dictionary)
- gui.game_loading.state_machine.machine.BaseTickingState - **DECLARES_METHOD** -> gui.game_loading.state_machine.machine.BaseTickingState._runTick (Runtime class dictionary)
- gui.game_loading.state_machine.machine.BaseTickingState - **DECLARES_METHOD** -> gui.game_loading.state_machine.machine.BaseTickingState._startTicker (Runtime class dictionary)
- gui.game_loading.state_machine.machine.BaseTickingState - **DECLARES_METHOD** -> gui.game_loading.state_machine.machine.BaseTickingState._task (Runtime class dictionary)
- gui.game_loading.state_machine.machine.BaseTickingState - **DECLARES_METHOD** -> gui.game_loading.state_machine.machine.BaseTickingState._onExited (Runtime class dictionary)
- gui.game_loading.state_machine.machine.BaseTickingState - **DECLARES_METHOD** -> gui.game_loading.state_machine.machine.BaseTickingState._start (Runtime class dictionary)
- gui.game_loading.state_machine.machine.BaseTickingState - **DECLARES_METHOD** -> gui.game_loading.state_machine.machine.BaseTickingState.clear (Runtime class dictionary)
- gui.game_loading.state_machine.machine.BaseTickingState - **DECLARES_METHOD** -> gui.game_loading.state_machine.machine.BaseTickingState._onEntered (Runtime class dictionary)
- gui.game_loading.state_machine.machine.GameLoadingStatesEvents - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- gui.game_loading.state_machine.machine.GameLoadingStatesEvents - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_loading.state_machine.machine.GameLoadingStatesEvents - **DECLARES_METHOD** -> gui.game_loading.state_machine.machine.GameLoadingStatesEvents._member_type_ (Runtime class dictionary)
- gui.game_loading.state_machine.machine - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.game_loading.state_machine.machine - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_loading.state_machine.machine.ClientInitToPlayerLoadingTransition - **INHERITS** -> gui.game_loading.state_machine.states.transitions.PlayerLoadingTransitionWithLastShownImage (Runtime class __bases__)
- gui.game_loading.state_machine.machine.ClientInitToPlayerLoadingTransition - **DECLARES_METHOD** -> gui.game_loading.state_machine.machine.ClientInitToPlayerLoadingTransition._getMinShowTime (Runtime class dictionary)
- gui.game_loading.state_machine.machine.IdleState - **INHERITS** -> gui.game_loading.state_machine.states.base.BaseState (Runtime class __bases__)
- gui.game_loading.state_machine.machine.IdleState - **DECLARES_METHOD** -> gui.game_loading.state_machine.machine.IdleState._onEntered (Runtime class dictionary)
- gui.game_loading.state_machine.machine.StringEvent - **INHERITS** -> frameworks_common.state_machine.events.StateEvent (Runtime class __bases__)
- gui.game_loading.state_machine.machine.StringEvent - **DECLARES_PROPERTY** -> gui.game_loading.state_machine.machine.StringEvent.token (Runtime property descriptor)
- gui.game_loading.state_machine.machine.LoadingTypes - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- gui.game_loading.state_machine.machine.LoadingTypes - **INHERITS** -> gui.game_loading.resources.consts.EnumWithValues (Runtime class __bases__)
- gui.game_loading.state_machine.machine.LoadingTypes - **DECLARES_METHOD** -> gui.game_loading.state_machine.machine.LoadingTypes._member_type_ (Runtime class dictionary)
- gui.game_loading.state_machine.machine.PlayerLoadingTransition - **INHERITS** -> gui.game_loading.state_machine.states.transitions.SourceToSingleTargetTransition (Runtime class __bases__)
- gui.game_loading.state_machine.machine.LoginScreenTransitionWithLastShownImage - **INHERITS** -> gui.game_loading.state_machine.states.transitions.LoginScreenTransition (Runtime class __bases__)
- gui.game_loading.state_machine.machine.LoginScreenTransitionWithLastShownImage - **DECLARES_METHOD** -> gui.game_loading.state_machine.machine.LoginScreenTransitionWithLastShownImage._apply (Runtime class dictionary)
- gui.game_loading.state_machine.machine.StateMachine - **INHERITS** -> frameworks_common.state_machine.states.State (Runtime class __bases__)
- gui.game_loading.state_machine.machine.StateMachine - **DECLARES_METHOD** -> gui.game_loading.state_machine.machine.StateMachine.removeState (Runtime class dictionary)
- gui.game_loading.state_machine.machine.StateMachine - **DECLARES_METHOD** -> gui.game_loading.state_machine.machine.StateMachine.isMachine (Runtime class dictionary)
- gui.game_loading.state_machine.machine.StateMachine - **DECLARES_METHOD** -> gui.game_loading.state_machine.machine.StateMachine.stop (Runtime class dictionary)
- gui.game_loading.state_machine.machine.StateMachine - **DECLARES_METHOD** -> gui.game_loading.state_machine.machine.StateMachine._StateMachine__acollect (Runtime class dictionary)
- gui.game_loading.state_machine.machine.StateMachine - **DECLARES_METHOD** -> gui.game_loading.state_machine.machine.StateMachine._StateMachine__restore (Runtime class dictionary)
- gui.game_loading.state_machine.machine.StateMachine - **DECLARES_METHOD** -> gui.game_loading.state_machine.machine.StateMachine.connect (Runtime class dictionary)
- gui.game_loading.state_machine.machine.StateMachine - **DECLARES_METHOD** -> gui.game_loading.state_machine.machine.StateMachine._StateMachine__notify (Runtime class dictionary)
- gui.game_loading.state_machine.machine.StateMachine - **DECLARES_METHOD** -> gui.game_loading.state_machine.machine.StateMachine._StateMachine__exit (Runtime class dictionary)
- gui.game_loading.state_machine.machine.StateMachine - **DECLARES_METHOD** -> gui.game_loading.state_machine.machine.StateMachine.disconnect (Runtime class dictionary)
- gui.game_loading.state_machine.machine.StateMachine - **DECLARES_METHOD** -> gui.game_loading.state_machine.machine.StateMachine.post (Runtime class dictionary)
- gui.game_loading.state_machine.machine.StateMachine - **DECLARES_METHOD** -> gui.game_loading.state_machine.machine.StateMachine._StateMachine__select (Runtime class dictionary)
- gui.game_loading.state_machine.machine.StateMachine - **DECLARES_METHOD** -> gui.game_loading.state_machine.machine.StateMachine.getStateByID (Runtime class dictionary)
- gui.game_loading.state_machine.machine.StateMachine - **DECLARES_METHOD** -> gui.game_loading.state_machine.machine.StateMachine.addState (Runtime class dictionary)
- gui.game_loading.state_machine.machine.StateMachine - **DECLARES_METHOD** -> gui.game_loading.state_machine.machine.StateMachine._StateMachine__dcollect (Runtime class dictionary)
- gui.game_loading.state_machine.machine.StateMachine - **DECLARES_METHOD** -> gui.game_loading.state_machine.machine.StateMachine._process (Runtime class dictionary)
- gui.game_loading.state_machine.machine.StateMachine - **DECLARES_METHOD** -> gui.game_loading.state_machine.machine.StateMachine._StateMachine__collect (Runtime class dictionary)
- gui.game_loading.state_machine.machine.StateMachine - **DECLARES_METHOD** -> gui.game_loading.state_machine.machine.StateMachine.start (Runtime class dictionary)
- gui.game_loading.state_machine.machine.StateMachine - **DECLARES_METHOD** -> gui.game_loading.state_machine.machine.StateMachine._StateMachine__pcollect (Runtime class dictionary)
- gui.game_loading.state_machine.machine.StateMachine - **DECLARES_METHOD** -> gui.game_loading.state_machine.machine.StateMachine._StateMachine__execute (Runtime class dictionary)
- gui.game_loading.state_machine.machine.StateMachine - **DECLARES_METHOD** -> gui.game_loading.state_machine.machine.StateMachine.isStateEntered (Runtime class dictionary)
- gui.game_loading.state_machine.machine.StateMachine - **DECLARES_METHOD** -> gui.game_loading.state_machine.machine.StateMachine._StateMachine__enter (Runtime class dictionary)
- gui.game_loading.state_machine.machine.StateMachine - **DECLARES_METHOD** -> gui.game_loading.state_machine.machine.StateMachine.isRunning (Runtime class dictionary)
- gui.game_loading.state_machine.machine.StateMachine - **DECLARES_METHOD** -> gui.game_loading.state_machine.machine.StateMachine._StateMachine__tick (Runtime class dictionary)
- gui.game_loading.state_machine.machine.LocalResources - **INHERITS** -> gui.game_loading.resources.base.BaseResources (Runtime class __bases__)
- gui.game_loading.state_machine.machine.LocalResources - **DECLARES_METHOD** -> gui.game_loading.state_machine.machine.LocalResources.reset (Runtime class dictionary)
- gui.game_loading.state_machine.machine.LocalResources - **DECLARES_METHOD** -> gui.game_loading.state_machine.machine.LocalResources.get (Runtime class dictionary)
- gui.game_loading.state_machine.machine.LocalResources - **DECLARES_METHOD** -> gui.game_loading.state_machine.machine.LocalResources.destroy (Runtime class dictionary)
- gui.game_loading.state_machine.machine.LocalResources - **DECLARES_METHOD** -> gui.game_loading.state_machine.machine.LocalResources._createIterator (Runtime class dictionary)
- gui.game_loading.state_machine.machine.LoginScreenState - **INHERITS** -> gui.game_loading.state_machine.states.slide.StaticSlideState (Runtime class __bases__)
- gui.game_loading.state_machine.machine.LoginScreenState - **DECLARES_PROPERTY** -> gui.game_loading.state_machine.machine.LoginScreenState.nextSlideDuration (Runtime property descriptor)
- gui.game_loading.state_machine.machine.LoginScreenState - **DECLARES_METHOD** -> gui.game_loading.state_machine.machine.LoginScreenState._onEntered (Runtime class dictionary)
- gui.game_loading.state_machine.machine.ClientInitState - **INHERITS** -> gui.game_loading.state_machine.states.base.BaseGroupTickingStates (Runtime class __bases__)
- gui.game_loading.state_machine.machine.ClientInitState - **DECLARES_PROPERTY** -> gui.game_loading.state_machine.machine.ClientInitState._logosLoadingState (Runtime property descriptor)
- gui.game_loading.state_machine.machine.ClientInitState - **DECLARES_METHOD** -> gui.game_loading.state_machine.machine.ClientInitState.configure (Runtime class dictionary)
- gui.game_loading.state_machine.machine.ClientInitState - **DECLARES_METHOD** -> gui.game_loading.state_machine.machine.ClientInitState.addTransitionToGroupState (Runtime class dictionary)
- gui.game_loading.state_machine.machine.ClientInitState - **DECLARES_PROPERTY** -> gui.game_loading.state_machine.machine.ClientInitState._clientLoadingStubState (Runtime property descriptor)
- gui.game_loading.state_machine.machine.ClientInitState - **DECLARES_PROPERTY** -> gui.game_loading.state_machine.machine.ClientInitState._clientLoadingState (Runtime property descriptor)
- gui.game_loading.state_machine.machine.LoginScreenToPlayerLoadingTransition - **INHERITS** -> gui.game_loading.state_machine.states.transitions.PlayerLoadingTransitionWithLastShownImage (Runtime class __bases__)
- gui.game_loading.state_machine.machine.LoginScreenToPlayerLoadingTransition - **DECLARES_METHOD** -> gui.game_loading.state_machine.machine.LoginScreenToPlayerLoadingTransition._getMinShowTime (Runtime class dictionary)
- gui.game_loading.state_machine.machine.BaseGroupTickingStates - **INHERITS** -> gui.game_loading.state_machine.states.base.BaseState (Runtime class __bases__)
- gui.game_loading.state_machine.machine.BaseGroupTickingStates - **DECLARES_METHOD** -> gui.game_loading.state_machine.machine.BaseGroupTickingStates.manualTick (Runtime class dictionary)
- gui.game_loading.state_machine.machine - **IMPORTS** -> wg_async (Runtime module namespace reference)
- gui.game_loading.state_machine.machine.CdnImagesResources - **INHERITS** -> gui.game_loading.resources.base.BaseResources (Runtime class __bases__)
- gui.game_loading.state_machine.machine.CdnImagesResources - **DECLARES_METHOD** -> gui.game_loading.state_machine.machine.CdnImagesResources.onDisconnected (Runtime class dictionary)
- gui.game_loading.state_machine.machine.CdnImagesResources - **DECLARES_METHOD** -> gui.game_loading.state_machine.machine.CdnImagesResources.get (Runtime class dictionary)
- gui.game_loading.state_machine.machine.CdnImagesResources - **DECLARES_METHOD** -> gui.game_loading.state_machine.machine.CdnImagesResources.destroy (Runtime class dictionary)
- gui.game_loading.state_machine.machine.CdnImagesResources - **DECLARES_METHOD** -> gui.game_loading.state_machine.machine.CdnImagesResources.onConnected (Runtime class dictionary)
- gui.game_loading.state_machine.machine.GameLoadingStates - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- gui.game_loading.state_machine.machine.GameLoadingStates - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_loading.state_machine.machine.GameLoadingStates - **DECLARES_METHOD** -> gui.game_loading.state_machine.machine.GameLoadingStates._member_type_ (Runtime class dictionary)
- gui.game_loading.state_machine.machine.PlayerLoadingState - **INHERITS** -> gui.game_loading.state_machine.states.base.BaseGroupTickingStates (Runtime class __bases__)
- gui.game_loading.state_machine.machine.PlayerLoadingState - **DECLARES_PROPERTY** -> gui.game_loading.state_machine.machine.PlayerLoadingState.progressState (Runtime property descriptor)
- gui.game_loading.state_machine.machine.PlayerLoadingState - **DECLARES_PROPERTY** -> gui.game_loading.state_machine.machine.PlayerLoadingState.mainState (Runtime property descriptor)
- gui.game_loading.state_machine.machine.PlayerLoadingState - **DECLARES_METHOD** -> gui.game_loading.state_machine.machine.PlayerLoadingState.configure (Runtime class dictionary)
- gui.game_loading.state_machine.machine.PlayerLoadingState - **DECLARES_PROPERTY** -> gui.game_loading.state_machine.machine.PlayerLoadingState.statusTextState (Runtime property descriptor)
- gui.game_loading.state_machine.machine.PlayerLoadingState - **DECLARES_METHOD** -> gui.game_loading.state_machine.machine.PlayerLoadingState.setRetainMilestones (Runtime class dictionary)
- gui.game_loading.state_machine.machine.PlayerLoadingState - **DECLARES_METHOD** -> gui.game_loading.state_machine.machine.PlayerLoadingState._onEntered (Runtime class dictionary)
- gui.game_loading.state_machine.machine.GameLoadingStateMachine - **INHERITS** -> frameworks_common.state_machine.machine.StateMachine (Runtime class __bases__)
- gui.game_loading.state_machine.machine.GameLoadingStateMachine - **DECLARES_PROPERTY** -> gui.game_loading.state_machine.machine.GameLoadingStateMachine.isGameLoadingComplete (Runtime property descriptor)
- gui.game_loading.state_machine.machine.GameLoadingStateMachine - **DECLARES_METHOD** -> gui.game_loading.state_machine.machine.GameLoadingStateMachine.configure (Runtime class dictionary)
- gui.game_loading.state_machine.machine.GameLoadingStateMachine - **DECLARES_METHOD** -> gui.game_loading.state_machine.machine.GameLoadingStateMachine.stop (Runtime class dictionary)
- gui.game_loading.state_machine.machine.GameLoadingStateMachine - **DECLARES_METHOD** -> gui.game_loading.state_machine.machine.GameLoadingStateMachine.onDisconnected (Runtime class dictionary)
- gui.game_loading.state_machine.machine.GameLoadingStateMachine - **DECLARES_PROPERTY** -> gui.game_loading.state_machine.machine.GameLoadingStateMachine.isLoading (Runtime property descriptor)
- gui.game_loading.state_machine.machine.GameLoadingStateMachine - **DECLARES_METHOD** -> gui.game_loading.state_machine.machine.GameLoadingStateMachine.onConnected (Runtime class dictionary)
- gui.game_loading.state_machine.machine.GameLoadingStateMachine - **DECLARES_METHOD** -> gui.game_loading.state_machine.machine.GameLoadingStateMachine.post (Runtime class dictionary)
- gui.game_loading.state_machine.machine.GameLoadingStateMachine - **DECLARES_METHOD** -> gui.game_loading.state_machine.machine.GameLoadingStateMachine.tick (Runtime class dictionary)
- gui.game_loading.state_machine.machine.GameLoadingStateMachine - **DECLARES_METHOD** -> gui.game_loading.state_machine.machine.GameLoadingStateMachine.wait (Runtime class dictionary)
- gui.game_loading.state_machine.machine.GameLoadingStateMachine - **DECLARES_METHOD** -> gui.game_loading.state_machine.machine.GameLoadingStateMachine.setGameLoadingComplete (Runtime class dictionary)
- gui.game_loading.state_machine.machine.GameLoadingStateMachine - **DECLARES_METHOD** -> gui.game_loading.state_machine.machine.GameLoadingStateMachine.idle (Runtime class dictionary)
- gui.game_loading.state_machine.machine.GameLoadingStateMachine - **DECLARES_METHOD** -> gui.game_loading.state_machine.machine.GameLoadingStateMachine.playerLoading (Runtime class dictionary)
- gui.game_loading.state_machine.machine.GameLoadingStateMachine - **DECLARES_METHOD** -> gui.game_loading.state_machine.machine.GameLoadingStateMachine.loginScreen (Runtime class dictionary)
- gui.game_loading.state_machine.machine.IdleTransition - **INHERITS** -> frameworks_common.state_machine.transitions.StringEventTransition (Runtime class __bases__)
- gui.game_loading.state_machine.machine.LoginScreenTransition - **INHERITS** -> gui.game_loading.state_machine.states.transitions.SourceToSingleTargetTransition (Runtime class __bases__)