# skeletons.gameplay

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Animation
- **Identifier:** REPL://module/skeletons.gameplay
- **Objects:** 21
- **Updated:** 2026-12-02 11:22:45

## Objects

### skeletons.gameplay

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/skeletons/gameplay.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "GameplayStateID", 
    "IGameplayLogic", 
    "OfflineEventID", 
    "PlayerEventID", 
    "ReplayEventID"
  ]
}

**Additional Topics:** Equipment and Consumables

### skeletons.gameplay.GameplayStateID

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

**Additional Topics:** Equipment and Consumables

### skeletons.gameplay.IGameplayLogic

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

**Additional Topics:** Equipment and Consumables

### skeletons.gameplay.IGameplayLogic.addOneshotObserver

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gameplay.IGameplayLogic"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### skeletons.gameplay.IGameplayLogic.addStateEnterBlocker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gameplay.IGameplayLogic"
}

**Additional Topics:** Equipment and Consumables

### skeletons.gameplay.IGameplayLogic.addStateExitBlocker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gameplay.IGameplayLogic"
}

**Additional Topics:** Equipment and Consumables

### skeletons.gameplay.IGameplayLogic.addStateObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, observer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gameplay.IGameplayLogic"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### skeletons.gameplay.IGameplayLogic.goToLoginByDisconnectRQ

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gameplay.IGameplayLogic"
}

**Additional Topics:** Equipment and Consumables

### skeletons.gameplay.IGameplayLogic.goToLoginByError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gameplay.IGameplayLogic"
}

**Additional Topics:** Equipment and Consumables

### skeletons.gameplay.IGameplayLogic.goToLoginByEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gameplay.IGameplayLogic"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### skeletons.gameplay.IGameplayLogic.goToLoginByKick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gameplay.IGameplayLogic"
}

**Additional Topics:** Equipment and Consumables

### skeletons.gameplay.IGameplayLogic.goToLoginByRQ

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gameplay.IGameplayLogic"
}

**Additional Topics:** Equipment and Consumables

### skeletons.gameplay.IGameplayLogic.postStateEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gameplay.IGameplayLogic"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### skeletons.gameplay.IGameplayLogic.quitFromGame

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gameplay.IGameplayLogic"
}

**Additional Topics:** Equipment and Consumables

### skeletons.gameplay.IGameplayLogic.removeStateObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, observer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gameplay.IGameplayLogic"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### skeletons.gameplay.IGameplayLogic.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gameplay.IGameplayLogic"
}

**Additional Topics:** Equipment and Consumables

### skeletons.gameplay.IGameplayLogic.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gameplay.IGameplayLogic"
}

**Additional Topics:** Equipment and Consumables

### skeletons.gameplay.IGameplayLogic.tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gameplay.IGameplayLogic"
}

**Additional Topics:** Equipment and Consumables, Timers and Scheduling

### skeletons.gameplay.OfflineEventID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "MAIN_LOOP_INITIALIZED", 
    "SYNCHRONIZED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### skeletons.gameplay.PlayerEventID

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

**Additional Topics:** Equipment and Consumables, Events and Handlers

### skeletons.gameplay.ReplayEventID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "REPLAY_FINISHED", 
    "REPLAY_NEXT", 
    "REPLAY_REWIND", 
    "REPLAY_VERSION_CONFIRMATION", 
    "REPLAY_VERSION_CONFIRMED", 
    "SERVER_REPLAY_ENTERING", 
    "SERVER_REPLAY_EXITING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Replays and Battle Recording

## Relationships

- skeletons.gameplay.IGameplayLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- skeletons.gameplay.IGameplayLogic - **DECLARES_METHOD** -> skeletons.gameplay.IGameplayLogic.goToLoginByRQ (Runtime class dictionary)
- skeletons.gameplay.IGameplayLogic - **DECLARES_METHOD** -> skeletons.gameplay.IGameplayLogic.addOneshotObserver (Runtime class dictionary)
- skeletons.gameplay.IGameplayLogic - **DECLARES_METHOD** -> skeletons.gameplay.IGameplayLogic.quitFromGame (Runtime class dictionary)
- skeletons.gameplay.IGameplayLogic - **DECLARES_METHOD** -> skeletons.gameplay.IGameplayLogic.stop (Runtime class dictionary)
- skeletons.gameplay.IGameplayLogic - **DECLARES_METHOD** -> skeletons.gameplay.IGameplayLogic.goToLoginByEvent (Runtime class dictionary)
- skeletons.gameplay.IGameplayLogic - **DECLARES_METHOD** -> skeletons.gameplay.IGameplayLogic.goToLoginByKick (Runtime class dictionary)
- skeletons.gameplay.IGameplayLogic - **DECLARES_METHOD** -> skeletons.gameplay.IGameplayLogic.goToLoginByError (Runtime class dictionary)
- skeletons.gameplay.IGameplayLogic - **DECLARES_METHOD** -> skeletons.gameplay.IGameplayLogic.addStateExitBlocker (Runtime class dictionary)
- skeletons.gameplay.IGameplayLogic - **DECLARES_METHOD** -> skeletons.gameplay.IGameplayLogic.tick (Runtime class dictionary)
- skeletons.gameplay.IGameplayLogic - **DECLARES_METHOD** -> skeletons.gameplay.IGameplayLogic.postStateEvent (Runtime class dictionary)
- skeletons.gameplay.IGameplayLogic - **DECLARES_METHOD** -> skeletons.gameplay.IGameplayLogic.removeStateObserver (Runtime class dictionary)
- skeletons.gameplay.IGameplayLogic - **DECLARES_METHOD** -> skeletons.gameplay.IGameplayLogic.addStateEnterBlocker (Runtime class dictionary)
- skeletons.gameplay.IGameplayLogic - **DECLARES_METHOD** -> skeletons.gameplay.IGameplayLogic.start (Runtime class dictionary)
- skeletons.gameplay.IGameplayLogic - **DECLARES_METHOD** -> skeletons.gameplay.IGameplayLogic.goToLoginByDisconnectRQ (Runtime class dictionary)
- skeletons.gameplay.IGameplayLogic - **DECLARES_METHOD** -> skeletons.gameplay.IGameplayLogic.addStateObserver (Runtime class dictionary)
- skeletons.gameplay.GameplayStateID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- skeletons.gameplay.ReplayEventID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- skeletons.gameplay.PlayerEventID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- skeletons.gameplay.OfflineEventID - **INHERITS** -> __builtin__.object (Runtime class __bases__)