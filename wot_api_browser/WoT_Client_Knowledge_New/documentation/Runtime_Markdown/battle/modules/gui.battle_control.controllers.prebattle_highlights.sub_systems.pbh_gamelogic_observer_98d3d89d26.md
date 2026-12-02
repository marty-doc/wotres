# gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer
- **Objects:** 47
- **Updated:** 2026-12-02 11:04:10

## Objects

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/prebattle_highlights/sub_systems/pbh_gamelogic_observer.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "ARENA_PERIOD", 
    "BasePbhSubSystem", 
    "BaseStateObserver", 
    "GameplayStateID", 
    "IGameplayLogic", 
    "PbhGameLogicObserver", 
    "PlayerEventID", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "g_playerEvents", 
    "logging", 
    "typing"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.ARENA_PERIOD

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "AFTERBATTLE", 
    "BATTLE", 
    "IDLE", 
    "PREBATTLE", 
    "WAITING"
  ], 
  "bases": []
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BasePbhSubSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "clear", 
    "isReady", 
    "startFlow", 
    "stopFlow", 
    "subscribe", 
    "unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BasePbhSubSystem.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BasePbhSubSystem"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BasePbhSubSystem.isReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BasePbhSubSystem"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BasePbhSubSystem.startFlow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BasePbhSubSystem"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BasePbhSubSystem.stopFlow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BasePbhSubSystem"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BasePbhSubSystem.subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BasePbhSubSystem"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BasePbhSubSystem.unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BasePbhSubSystem"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BaseStateObserver

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "clear", 
    "isObservingState", 
    "onEnterState", 
    "onExitState", 
    "onStateChanged"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BaseStateObserver.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BaseStateObserver"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BaseStateObserver.isObservingState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BaseStateObserver"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BaseStateObserver.onEnterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BaseStateObserver"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BaseStateObserver.onExitState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BaseStateObserver"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BaseStateObserver.onStateChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BaseStateObserver"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.GameplayStateID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "ACCOUNT", 
    "ACCOUNT_ENTERING", 
    "ACCOUNT_EXITING", 
    "ACCOUNT_SHOW_GUI", 
    "AVATAR", 
    "AVATAR_ARENA_INFO", 
    "AVATAR_ARENA_LOADED", 
    "AVATAR_ENTERING", 
    "AVATAR_EXITING", 
    "AVATAR_SHOW_GUI", 
    "BATTLE", 
    "BATTLE_REPLAY", 
    "BATTLE_REPLAY_FINISHED", 
    "BATTLE_REPLAY_LOADING", 
    "BATTLE_REPLAY_NEXT", 
    "BATTLE_REPLAY_PLAYING", 
    "BATTLE_REPLAY_REWIND", 
    "BATTLE_REPLAY_STARTING", 
    "BATTLE_REPLAY_VERSION_DIFFERS", 
    "LOGIN", 
    "OFFLINE", 
    "ONLINE", 
    "PREBATTLE", 
    "PREBATTLE_HIGHLIGHTS", 
    "PREBATTLE_LOADING", 
    "SERVER_REPLAY_ENTERING", 
    "SERVER_REPLAY_EXITING", 
    "SYNCHRONIZATION", 
    "WAITING_MAIN_LOOP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "addOneshotObserver", 
    "addStateEnterBlocker", 
    "addStateExitBlocker", 
    "addStateObserver", 
    "goToLoginByDisconnectRQ", 
    "goToLoginByError", 
    "goToLoginByEvent", 
    "goToLoginByKick", 
    "goToLoginByRQ", 
    "postStateEvent", 
    "quitFromGame", 
    "removeStateObserver", 
    "start", 
    "stop", 
    "tick"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic.addOneshotObserver

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic.addStateEnterBlocker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic.addStateExitBlocker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic.addStateObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, observer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic.goToLoginByDisconnectRQ

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic.goToLoginByError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic.goToLoginByEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic.goToLoginByKick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic.goToLoginByRQ

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic.postStateEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic.quitFromGame

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic.removeStateObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, observer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic.tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_PbhGameLogicObserver__gameplayLogic", 
    "_PbhGameLogicObserver__onArenaPeriodChange", 
    "_PbhGameLogicObserver__tryCallReadyCallback", 
    "clear", 
    "isObservingState", 
    "isReady", 
    "onEnterState", 
    "postPbhEnd", 
    "startFlow", 
    "stopFlow", 
    "subscribe", 
    "unsubscribe"
  ], 
  "bases": [
    "gui.battle_control.controllers.prebattle_highlights.sub_systems.base_sub_system.BasePbhSubSystem", 
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver._PbhGameLogicObserver__onArenaPeriodChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver._PbhGameLogicObserver__tryCallReadyCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver.isObservingState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver.isReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver.onEnterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver.postPbhEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver.startFlow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver.stopFlow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver.subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver.unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PlayerEventID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ACCOUNT_BECOME_NON_PLAYER", 
    "ACCOUNT_BECOME_PLAYER", 
    "ACCOUNT_SHOW_GUI", 
    "AVATAR_ARENA_INFO", 
    "AVATAR_ARENA_LOADED", 
    "AVATAR_ARENA_LOADING", 
    "AVATAR_BECOME_NON_PLAYER", 
    "AVATAR_BECOME_PLAYER", 
    "AVATAR_SHOW_GUI", 
    "BATTLE_START", 
    "NON_PLAYER_BECOME_PLAYER", 
    "PREBATTLE_HIGHLIGHTS_START", 
    "PREBATTLE_START"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.g_playerEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

**Additional Topics:** Events and Handlers, Client-Server Communication, Entities and Components, Equipment and Consumables

## Relationships

- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.GameplayStateID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BaseStateObserver - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BaseStateObserver - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BaseStateObserver.onStateChanged (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BaseStateObserver - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BaseStateObserver.onExitState (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BaseStateObserver - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BaseStateObserver.isObservingState (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BaseStateObserver - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BaseStateObserver.clear (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BaseStateObserver - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BaseStateObserver.onEnterState (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BasePbhSubSystem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BasePbhSubSystem - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BasePbhSubSystem.startFlow (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BasePbhSubSystem - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BasePbhSubSystem.clear (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BasePbhSubSystem - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BasePbhSubSystem.isReady (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BasePbhSubSystem - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BasePbhSubSystem.subscribe (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BasePbhSubSystem - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BasePbhSubSystem.unsubscribe (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BasePbhSubSystem - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.BasePbhSubSystem.stopFlow (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver - **INHERITS** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.base_sub_system.BasePbhSubSystem (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver - **INHERITS** -> frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver.startFlow (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver._PbhGameLogicObserver__tryCallReadyCallback (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver.clear (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver.onEnterState (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver.subscribe (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver.isReady (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver.unsubscribe (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver.stopFlow (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver.postPbhEnd (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver._PbhGameLogicObserver__onArenaPeriodChange (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PbhGameLogicObserver.isObservingState (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.PlayerEventID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic.goToLoginByRQ (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic.addOneshotObserver (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic.quitFromGame (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic.stop (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic.goToLoginByEvent (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic.goToLoginByKick (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic.goToLoginByError (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic.addStateExitBlocker (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic.tick (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic.postStateEvent (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic.removeStateObserver (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic.addStateEnterBlocker (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic.start (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic.goToLoginByDisconnectRQ (Runtime class dictionary)
- gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic - **DECLARES_METHOD** -> gui.battle_control.controllers.prebattle_highlights.sub_systems.pbh_gamelogic_observer.IGameplayLogic.addStateObserver (Runtime class dictionary)