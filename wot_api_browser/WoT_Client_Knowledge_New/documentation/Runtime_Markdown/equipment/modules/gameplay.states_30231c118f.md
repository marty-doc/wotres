# gameplay.states

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gameplay.states
- **Objects:** 111
- **Updated:** 2026-12-02 11:00:04

## Objects

### gameplay.states

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gameplay/states.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "AccountState", 
    "AvatarState", 
    "BattleReplay", 
    "BattleReplayInitState", 
    "BattleReplayLoadingState", 
    "BattleReplayPlayingState", 
    "BigWorld", 
    "BlockableTransition", 
    "BlockingState", 
    "GameplayStateID", 
    "IS_DEVELOPMENT", 
    "InBattleState", 
    "Milestones", 
    "OfflineEventID", 
    "OfflineState", 
    "OnlineState", 
    "PlayerEventID", 
    "ReplayEventID", 
    "State", 
    "StateFlags", 
    "StringEvent", 
    "StringEventTransition", 
    "SynchronizationState", 
    "SyncingProgress", 
    "WaitingMainLoopState", 
    "_logger", 
    "absolute_import", 
    "enum", 
    "g_playerEvents", 
    "gameLoading", 
    "logging", 
    "pdc", 
    "safeCancelCallback", 
    "typing", 
    "wg_async"
  ]
}

### gameplay.states.AccountState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_Node__counter", 
    "configure", 
    "entering", 
    "exiting", 
    "showGUI"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.State"
  ]
}

### gameplay.states.AccountState.configure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.states.AccountState"
}

**Additional Topics:** Resources and Configuration

### gameplay.states.AccountState.entering

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gameplay.states.AccountState"
}

### gameplay.states.AccountState.exiting

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gameplay.states.AccountState"
}

### gameplay.states.AccountState.showGUI

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gameplay.states.AccountState"
}

### gameplay.states.AvatarState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_Node__counter", 
    "arenaInfo", 
    "arenaLoaded", 
    "configure", 
    "entering", 
    "exiting", 
    "showGUI"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.State"
  ]
}

**Additional Topics:** Entities and Components

### gameplay.states.AvatarState.arenaInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gameplay.states.AvatarState"
}

**Additional Topics:** Battle Logic, Entities and Components

### gameplay.states.AvatarState.arenaLoaded

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gameplay.states.AvatarState"
}

**Additional Topics:** Battle Logic, Entities and Components

### gameplay.states.AvatarState.configure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.states.AvatarState"
}

**Additional Topics:** Entities and Components, Resources and Configuration

### gameplay.states.AvatarState.entering

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gameplay.states.AvatarState"
}

**Additional Topics:** Entities and Components

### gameplay.states.AvatarState.exiting

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gameplay.states.AvatarState"
}

**Additional Topics:** Entities and Components

### gameplay.states.AvatarState.showGUI

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gameplay.states.AvatarState"
}

**Additional Topics:** Entities and Components

### gameplay.states.BattleReplayInitState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "configure", 
    "differs", 
    "loading", 
    "nextReplay", 
    "starting", 
    "synchronization", 
    "waitingMainLoop"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.State"
  ]
}

**Additional Topics:** Battle Logic, Replays and Battle Recording

### gameplay.states.BattleReplayInitState.configure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.states.BattleReplayInitState"
}

**Additional Topics:** Battle Logic, Replays and Battle Recording, Resources and Configuration

### gameplay.states.BattleReplayInitState.differs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gameplay.states.BattleReplayInitState"
}

**Additional Topics:** Battle Logic, Replays and Battle Recording

### gameplay.states.BattleReplayInitState.loading

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gameplay.states.BattleReplayInitState"
}

**Additional Topics:** Battle Logic, Replays and Battle Recording

### gameplay.states.BattleReplayInitState.nextReplay

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gameplay.states.BattleReplayInitState"
}

**Additional Topics:** Battle Logic, Replays and Battle Recording

### gameplay.states.BattleReplayInitState.starting

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gameplay.states.BattleReplayInitState"
}

**Additional Topics:** Battle Logic, Replays and Battle Recording

### gameplay.states.BattleReplayInitState.synchronization

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gameplay.states.BattleReplayInitState"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Replays and Battle Recording

### gameplay.states.BattleReplayInitState.waitingMainLoop

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gameplay.states.BattleReplayInitState"
}

**Additional Topics:** Battle Logic, Replays and Battle Recording

### gameplay.states.BattleReplayLoadingState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "enter"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.State"
  ]
}

**Additional Topics:** Battle Logic, Replays and Battle Recording

### gameplay.states.BattleReplayLoadingState.enter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.states.BattleReplayLoadingState"
}

**Additional Topics:** Battle Logic, Replays and Battle Recording

### gameplay.states.BattleReplayPlayingState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "avatar", 
    "configure", 
    "finish", 
    "rewind"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.State"
  ]
}

**Additional Topics:** Battle Logic, Replays and Battle Recording

### gameplay.states.BattleReplayPlayingState.avatar

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gameplay.states.BattleReplayPlayingState"
}

**Additional Topics:** Battle Logic, Entities and Components, Replays and Battle Recording

### gameplay.states.BattleReplayPlayingState.configure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, initialization)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.states.BattleReplayPlayingState"
}

**Additional Topics:** Battle Logic, Replays and Battle Recording, Resources and Configuration

### gameplay.states.BattleReplayPlayingState.finish

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gameplay.states.BattleReplayPlayingState"
}

**Additional Topics:** Battle Logic, Replays and Battle Recording

### gameplay.states.BattleReplayPlayingState.rewind

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gameplay.states.BattleReplayPlayingState"
}

**Additional Topics:** Battle Logic, Replays and Battle Recording

### gameplay.states.BlockableTransition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_Node__counter", 
    "_repostWhenUnblocked", 
    "_sourceAndTargetSatisfied", 
    "clear", 
    "execute"
  ], 
  "bases": [
    "frameworks_common.state_machine.transitions.StringEventTransition"
  ]
}

### gameplay.states.BlockableTransition._repostWhenUnblocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.states.BlockableTransition"
}

### gameplay.states.BlockableTransition._sourceAndTargetSatisfied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.states.BlockableTransition"
}

### gameplay.states.BlockableTransition.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.states.BlockableTransition"
}

### gameplay.states.BlockableTransition.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.states.BlockableTransition"
}

### gameplay.states.BlockingState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_Node__counter", 
    "clear"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.State", 
    "gameplay.blockers.BlockingStateMixin"
  ]
}

### gameplay.states.BlockingState.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.states.BlockingState"
}

### gameplay.states.GameplayStateID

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

### gameplay.states.IS_DEVELOPMENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### gameplay.states.InBattleState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_Node__counter", 
    "battle", 
    "configure", 
    "prebattle", 
    "prebattleHighlihgts"
  ], 
  "bases": [
    "gameplay.blockers.BlockingState"
  ]
}

**Additional Topics:** Battle Logic

### gameplay.states.InBattleState.battle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gameplay.states.InBattleState"
}

**Additional Topics:** Battle Logic

### gameplay.states.InBattleState.configure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.states.InBattleState"
}

**Additional Topics:** Battle Logic, Resources and Configuration

### gameplay.states.InBattleState.prebattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gameplay.states.InBattleState"
}

**Additional Topics:** Battle Logic

### gameplay.states.InBattleState.prebattleHighlihgts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gameplay.states.InBattleState"
}

**Additional Topics:** Battle Logic

### gameplay.states.Milestones

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "CLIENT_LOADING", 
    "CONNECTION", 
    "DISCOUNTS", 
    "DOSSIER", 
    "ENTER", 
    "HANGAR_READY", 
    "HANGAR_SPACE", 
    "HANGAR_SPACE_VEHICLE", 
    "HANGAR_UI_READY", 
    "INVENTORY", 
    "LOAD_CONTENT", 
    "ONBOARDING_ENQUEUED", 
    "PLAYER_DATA", 
    "RECYCLE_BIN", 
    "SAVING_PDC", 
    "SHOP", 
    "SYNCHRONIZE", 
    "UPDATE_VEHICLE", 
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

### gameplay.states.Milestones._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.states.Milestones"
}

### gameplay.states.OfflineEventID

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

**Additional Topics:** Events and Handlers

### gameplay.states.OfflineState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_Node__counter", 
    "configure", 
    "login", 
    "synchronization", 
    "waitingMainLoop"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.State"
  ]
}

### gameplay.states.OfflineState.configure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.states.OfflineState"
}

**Additional Topics:** Resources and Configuration

### gameplay.states.OfflineState.login

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gameplay.states.OfflineState"
}

### gameplay.states.OfflineState.synchronization

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gameplay.states.OfflineState"
}

**Additional Topics:** Client-Server Communication

### gameplay.states.OfflineState.waitingMainLoop

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gameplay.states.OfflineState"
}

### gameplay.states.OnlineState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_Node__counter", 
    "account", 
    "avatar", 
    "configure"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.State"
  ]
}

### gameplay.states.OnlineState.account

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gameplay.states.OnlineState"
}

### gameplay.states.OnlineState.avatar

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gameplay.states.OnlineState"
}

**Additional Topics:** Entities and Components

### gameplay.states.OnlineState.configure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offline)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.states.OnlineState"
}

**Additional Topics:** Resources and Configuration

### gameplay.states.PlayerEventID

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

**Additional Topics:** Events and Handlers

### gameplay.states.ReplayEventID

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

**Additional Topics:** Events and Handlers, Replays and Battle Recording

### gameplay.states.State

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "_Node__counter", 
    "_State__descendantsCache", 
    "_State__flags", 
    "_State__isEntered", 
    "_State__stateID", 
    "_onEntered", 
    "_onExited", 
    "addChild", 
    "addChildState", 
    "addTransition", 
    "clear", 
    "configure", 
    "enter", 
    "exit", 
    "getChildrenStates", 
    "getEnteredChildrenStates", 
    "getFlags", 
    "getHistoryStates", 
    "getInitial", 
    "getMachine", 
    "getRecursiveChildrenStates", 
    "getStateID", 
    "getTransitions", 
    "isAtomic", 
    "isCompound", 
    "isEntered", 
    "isFinal", 
    "isHistory", 
    "isInitial", 
    "isMachine", 
    "isParallel", 
    "isSingular", 
    "removeChild", 
    "removeChildState", 
    "removeTransition"
  ], 
  "bases": [
    "frameworks_common.state_machine.node.Node"
  ]
}

### gameplay.states.State._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.states.State"
}

### gameplay.states.State._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.states.State"
}

### gameplay.states.State.addChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.states.State"
}

### gameplay.states.State.addChildState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.states.State"
}

### gameplay.states.State.addTransition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.states.State"
}

### gameplay.states.State.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.states.State"
}

### gameplay.states.State.configure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.states.State"
}

**Additional Topics:** Resources and Configuration

### gameplay.states.State.enter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.states.State"
}

### gameplay.states.State.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.states.State"
}

### gameplay.states.State.getChildrenStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.states.State"
}

### gameplay.states.State.getEnteredChildrenStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.states.State"
}

### gameplay.states.State.getFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.states.State"
}

### gameplay.states.State.getHistoryStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.states.State"
}

### gameplay.states.State.getInitial

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.states.State"
}

### gameplay.states.State.getMachine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.states.State"
}

### gameplay.states.State.getRecursiveChildrenStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.states.State"
}

### gameplay.states.State.getStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.states.State"
}

### gameplay.states.State.getTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.states.State"
}

### gameplay.states.State.isAtomic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.states.State"
}

### gameplay.states.State.isCompound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.states.State"
}

### gameplay.states.State.isEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.states.State"
}

### gameplay.states.State.isFinal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.states.State"
}

### gameplay.states.State.isHistory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.states.State"
}

### gameplay.states.State.isInitial

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.states.State"
}

### gameplay.states.State.isMachine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.states.State"
}

### gameplay.states.State.isParallel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.states.State"
}

### gameplay.states.State.isSingular

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.states.State"
}

### gameplay.states.State.removeChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.states.State"
}

### gameplay.states.State.removeChildState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.states.State"
}

### gameplay.states.State.removeTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.states.State"
}

### gameplay.states.StateFlags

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

### gameplay.states.StringEvent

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

**Additional Topics:** Events and Handlers

### gameplay.states.StringEvent.token

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gameplay.states.StringEvent"
}

**Additional Topics:** Events and Handlers

### gameplay.states.StringEventTransition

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

**Additional Topics:** Events and Handlers

### gameplay.states.StringEventTransition.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.states.StringEventTransition"
}

**Additional Topics:** Events and Handlers

### gameplay.states.SynchronizationState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_GAME_LOADING_TIMEOUT", 
    "_Node__counter", 
    "_PDC_SAVING_TIMEOUT", 
    "_fireSavingPDCEvent", 
    "_onCompleteEvent", 
    "_onEntered", 
    "_onExited", 
    "_savePDC", 
    "_sync", 
    "_syncProgress", 
    "clear"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.State"
  ]
}

**Additional Topics:** Client-Server Communication

### gameplay.states.SynchronizationState._fireSavingPDCEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.states.SynchronizationState"
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### gameplay.states.SynchronizationState._onCompleteEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.states.SynchronizationState"
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### gameplay.states.SynchronizationState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.states.SynchronizationState"
}

**Additional Topics:** Client-Server Communication

### gameplay.states.SynchronizationState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.states.SynchronizationState"
}

**Additional Topics:** Client-Server Communication

### gameplay.states.SynchronizationState._sync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.states.SynchronizationState"
}

**Additional Topics:** Client-Server Communication

### gameplay.states.SynchronizationState.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.states.SynchronizationState"
}

**Additional Topics:** Client-Server Communication

### gameplay.states.SyncingProgress

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "CANCELED", 
    "COMPLETE", 
    "NOT_STARTED", 
    "SYNCING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Client-Server Communication

### gameplay.states.SyncingProgress._member_type_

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
  "owner_class": "gameplay.states.SyncingProgress"
}

**Additional Topics:** Client-Server Communication, Localization and Text

### gameplay.states.WaitingMainLoopState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_Node__counter", 
    "_callbackId", 
    "_cancelWaiting", 
    "_initWaiting", 
    "_onCompleteEvent", 
    "_onEntered", 
    "_onExited", 
    "clear"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.State"
  ]
}

### gameplay.states.WaitingMainLoopState._cancelWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.states.WaitingMainLoopState"
}

### gameplay.states.WaitingMainLoopState._initWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.states.WaitingMainLoopState"
}

### gameplay.states.WaitingMainLoopState._onCompleteEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.states.WaitingMainLoopState"
}

**Additional Topics:** Events and Handlers

### gameplay.states.WaitingMainLoopState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.states.WaitingMainLoopState"
}

### gameplay.states.WaitingMainLoopState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.states.WaitingMainLoopState"
}

### gameplay.states.WaitingMainLoopState.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gameplay.states.WaitingMainLoopState"
}

### gameplay.states._logger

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

**Additional Topics:** Logging and Diagnostics

### gameplay.states.g_playerEvents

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

**Additional Topics:** Events and Handlers

### gameplay.states.safeCancelCallback

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (callbackID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Events and Handlers

## Relationships

- gameplay.states.BattleReplayLoadingState - **INHERITS** -> frameworks_common.state_machine.states.State (Runtime class __bases__)
- gameplay.states.BattleReplayLoadingState - **DECLARES_METHOD** -> gameplay.states.BattleReplayLoadingState.enter (Runtime class dictionary)
- gameplay.states.StringEventTransition - **INHERITS** -> frameworks_common.state_machine.transitions.BaseTransition (Runtime class __bases__)
- gameplay.states.StringEventTransition - **DECLARES_METHOD** -> gameplay.states.StringEventTransition.execute (Runtime class dictionary)
- gameplay.states - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- gameplay.states.ReplayEventID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gameplay.states.SynchronizationState - **INHERITS** -> frameworks_common.state_machine.states.State (Runtime class __bases__)
- gameplay.states.SynchronizationState - **DECLARES_METHOD** -> gameplay.states.SynchronizationState._sync (Runtime class dictionary)
- gameplay.states.SynchronizationState - **DECLARES_METHOD** -> gameplay.states.SynchronizationState._onEntered (Runtime class dictionary)
- gameplay.states.SynchronizationState - **DECLARES_METHOD** -> gameplay.states.SynchronizationState.clear (Runtime class dictionary)
- gameplay.states.SynchronizationState - **DECLARES_METHOD** -> gameplay.states.SynchronizationState._onExited (Runtime class dictionary)
- gameplay.states.SynchronizationState - **DECLARES_METHOD** -> gameplay.states.SynchronizationState._fireSavingPDCEvent (Runtime class dictionary)
- gameplay.states.SynchronizationState - **DECLARES_METHOD** -> gameplay.states.SynchronizationState._onCompleteEvent (Runtime class dictionary)
- gameplay.states.BattleReplayInitState - **INHERITS** -> frameworks_common.state_machine.states.State (Runtime class __bases__)
- gameplay.states.BattleReplayInitState - **DECLARES_PROPERTY** -> gameplay.states.BattleReplayInitState.loading (Runtime property descriptor)
- gameplay.states.BattleReplayInitState - **DECLARES_METHOD** -> gameplay.states.BattleReplayInitState.configure (Runtime class dictionary)
- gameplay.states.BattleReplayInitState - **DECLARES_PROPERTY** -> gameplay.states.BattleReplayInitState.nextReplay (Runtime property descriptor)
- gameplay.states.BattleReplayInitState - **DECLARES_PROPERTY** -> gameplay.states.BattleReplayInitState.synchronization (Runtime property descriptor)
- gameplay.states.BattleReplayInitState - **DECLARES_PROPERTY** -> gameplay.states.BattleReplayInitState.differs (Runtime property descriptor)
- gameplay.states.BattleReplayInitState - **DECLARES_PROPERTY** -> gameplay.states.BattleReplayInitState.waitingMainLoop (Runtime property descriptor)
- gameplay.states.BattleReplayInitState - **DECLARES_PROPERTY** -> gameplay.states.BattleReplayInitState.starting (Runtime property descriptor)
- gameplay.states - **IMPORTS** -> enum (Runtime module namespace reference)
- gameplay.states.AccountState - **INHERITS** -> frameworks_common.state_machine.states.State (Runtime class __bases__)
- gameplay.states.AccountState - **DECLARES_PROPERTY** -> gameplay.states.AccountState.showGUI (Runtime property descriptor)
- gameplay.states.AccountState - **DECLARES_METHOD** -> gameplay.states.AccountState.configure (Runtime class dictionary)
- gameplay.states.AccountState - **DECLARES_PROPERTY** -> gameplay.states.AccountState.entering (Runtime property descriptor)
- gameplay.states.AccountState - **DECLARES_PROPERTY** -> gameplay.states.AccountState.exiting (Runtime property descriptor)
- gameplay.states.State - **INHERITS** -> frameworks_common.state_machine.node.Node (Runtime class __bases__)
- gameplay.states.State - **DECLARES_METHOD** -> gameplay.states.State.getMachine (Runtime class dictionary)
- gameplay.states.State - **DECLARES_METHOD** -> gameplay.states.State.isMachine (Runtime class dictionary)
- gameplay.states.State - **DECLARES_METHOD** -> gameplay.states.State.addChild (Runtime class dictionary)
- gameplay.states.State - **DECLARES_METHOD** -> gameplay.states.State.getTransitions (Runtime class dictionary)
- gameplay.states.State - **DECLARES_METHOD** -> gameplay.states.State.isSingular (Runtime class dictionary)
- gameplay.states.State - **DECLARES_METHOD** -> gameplay.states.State.getEnteredChildrenStates (Runtime class dictionary)
- gameplay.states.State - **DECLARES_METHOD** -> gameplay.states.State._onExited (Runtime class dictionary)
- gameplay.states.State - **DECLARES_METHOD** -> gameplay.states.State.isInitial (Runtime class dictionary)
- gameplay.states.State - **DECLARES_METHOD** -> gameplay.states.State.getRecursiveChildrenStates (Runtime class dictionary)
- gameplay.states.State - **DECLARES_METHOD** -> gameplay.states.State.getHistoryStates (Runtime class dictionary)
- gameplay.states.State - **DECLARES_METHOD** -> gameplay.states.State.isParallel (Runtime class dictionary)
- gameplay.states.State - **DECLARES_METHOD** -> gameplay.states.State.removeTransition (Runtime class dictionary)
- gameplay.states.State - **DECLARES_METHOD** -> gameplay.states.State.isEntered (Runtime class dictionary)
- gameplay.states.State - **DECLARES_METHOD** -> gameplay.states.State.isCompound (Runtime class dictionary)
- gameplay.states.State - **DECLARES_METHOD** -> gameplay.states.State.exit (Runtime class dictionary)
- gameplay.states.State - **DECLARES_METHOD** -> gameplay.states.State.addChildState (Runtime class dictionary)
- gameplay.states.State - **DECLARES_METHOD** -> gameplay.states.State.isHistory (Runtime class dictionary)
- gameplay.states.State - **DECLARES_METHOD** -> gameplay.states.State.isAtomic (Runtime class dictionary)
- gameplay.states.State - **DECLARES_METHOD** -> gameplay.states.State.configure (Runtime class dictionary)
- gameplay.states.State - **DECLARES_METHOD** -> gameplay.states.State.getInitial (Runtime class dictionary)
- gameplay.states.State - **DECLARES_METHOD** -> gameplay.states.State.removeChildState (Runtime class dictionary)
- gameplay.states.State - **DECLARES_METHOD** -> gameplay.states.State.addTransition (Runtime class dictionary)
- gameplay.states.State - **DECLARES_METHOD** -> gameplay.states.State.clear (Runtime class dictionary)
- gameplay.states.State - **DECLARES_METHOD** -> gameplay.states.State.isFinal (Runtime class dictionary)
- gameplay.states.State - **DECLARES_METHOD** -> gameplay.states.State.getChildrenStates (Runtime class dictionary)
- gameplay.states.State - **DECLARES_METHOD** -> gameplay.states.State.removeChild (Runtime class dictionary)
- gameplay.states.State - **DECLARES_METHOD** -> gameplay.states.State.getStateID (Runtime class dictionary)
- gameplay.states.State - **DECLARES_METHOD** -> gameplay.states.State.enter (Runtime class dictionary)
- gameplay.states.State - **DECLARES_METHOD** -> gameplay.states.State.getFlags (Runtime class dictionary)
- gameplay.states.State - **DECLARES_METHOD** -> gameplay.states.State._onEntered (Runtime class dictionary)
- gameplay.states.Milestones - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- gameplay.states.Milestones - **INHERITS** -> gui.game_loading.resources.consts.EnumWithValues (Runtime class __bases__)
- gameplay.states.Milestones - **DECLARES_METHOD** -> gameplay.states.Milestones._member_type_ (Runtime class dictionary)
- gameplay.states.OfflineEventID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gameplay.states - **IMPORTS** -> wg_async (Runtime module namespace reference)
- gameplay.states.StringEvent - **INHERITS** -> frameworks_common.state_machine.events.StateEvent (Runtime class __bases__)
- gameplay.states.StringEvent - **DECLARES_PROPERTY** -> gameplay.states.StringEvent.token (Runtime property descriptor)
- gameplay.states.StateFlags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gameplay.states.BlockableTransition - **INHERITS** -> frameworks_common.state_machine.transitions.StringEventTransition (Runtime class __bases__)
- gameplay.states.BlockableTransition - **DECLARES_METHOD** -> gameplay.states.BlockableTransition._repostWhenUnblocked (Runtime class dictionary)
- gameplay.states.BlockableTransition - **DECLARES_METHOD** -> gameplay.states.BlockableTransition.execute (Runtime class dictionary)
- gameplay.states.BlockableTransition - **DECLARES_METHOD** -> gameplay.states.BlockableTransition._sourceAndTargetSatisfied (Runtime class dictionary)
- gameplay.states.BlockableTransition - **DECLARES_METHOD** -> gameplay.states.BlockableTransition.clear (Runtime class dictionary)
- gameplay.states.GameplayStateID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gameplay.states - **IMPORTS** -> logging (Runtime module namespace reference)
- gameplay.states.InBattleState - **INHERITS** -> gameplay.blockers.BlockingState (Runtime class __bases__)
- gameplay.states.InBattleState - **DECLARES_PROPERTY** -> gameplay.states.InBattleState.prebattle (Runtime property descriptor)
- gameplay.states.InBattleState - **DECLARES_PROPERTY** -> gameplay.states.InBattleState.prebattleHighlihgts (Runtime property descriptor)
- gameplay.states.InBattleState - **DECLARES_METHOD** -> gameplay.states.InBattleState.configure (Runtime class dictionary)
- gameplay.states.InBattleState - **DECLARES_PROPERTY** -> gameplay.states.InBattleState.battle (Runtime property descriptor)
- gameplay.states.WaitingMainLoopState - **INHERITS** -> frameworks_common.state_machine.states.State (Runtime class __bases__)
- gameplay.states.WaitingMainLoopState - **DECLARES_METHOD** -> gameplay.states.WaitingMainLoopState.clear (Runtime class dictionary)
- gameplay.states.WaitingMainLoopState - **DECLARES_METHOD** -> gameplay.states.WaitingMainLoopState._cancelWaiting (Runtime class dictionary)
- gameplay.states.WaitingMainLoopState - **DECLARES_METHOD** -> gameplay.states.WaitingMainLoopState._initWaiting (Runtime class dictionary)
- gameplay.states.WaitingMainLoopState - **DECLARES_METHOD** -> gameplay.states.WaitingMainLoopState._onExited (Runtime class dictionary)
- gameplay.states.WaitingMainLoopState - **DECLARES_METHOD** -> gameplay.states.WaitingMainLoopState._onEntered (Runtime class dictionary)
- gameplay.states.WaitingMainLoopState - **DECLARES_METHOD** -> gameplay.states.WaitingMainLoopState._onCompleteEvent (Runtime class dictionary)
- gameplay.states.OfflineState - **INHERITS** -> frameworks_common.state_machine.states.State (Runtime class __bases__)
- gameplay.states.OfflineState - **DECLARES_PROPERTY** -> gameplay.states.OfflineState.synchronization (Runtime property descriptor)
- gameplay.states.OfflineState - **DECLARES_METHOD** -> gameplay.states.OfflineState.configure (Runtime class dictionary)
- gameplay.states.OfflineState - **DECLARES_PROPERTY** -> gameplay.states.OfflineState.login (Runtime property descriptor)
- gameplay.states.OfflineState - **DECLARES_PROPERTY** -> gameplay.states.OfflineState.waitingMainLoop (Runtime property descriptor)
- gameplay.states.BattleReplayPlayingState - **INHERITS** -> frameworks_common.state_machine.states.State (Runtime class __bases__)
- gameplay.states.BattleReplayPlayingState - **DECLARES_PROPERTY** -> gameplay.states.BattleReplayPlayingState.finish (Runtime property descriptor)
- gameplay.states.BattleReplayPlayingState - **DECLARES_METHOD** -> gameplay.states.BattleReplayPlayingState.configure (Runtime class dictionary)
- gameplay.states.BattleReplayPlayingState - **DECLARES_PROPERTY** -> gameplay.states.BattleReplayPlayingState.rewind (Runtime property descriptor)
- gameplay.states.BattleReplayPlayingState - **DECLARES_PROPERTY** -> gameplay.states.BattleReplayPlayingState.avatar (Runtime property descriptor)
- gameplay.states.OnlineState - **INHERITS** -> frameworks_common.state_machine.states.State (Runtime class __bases__)
- gameplay.states.OnlineState - **DECLARES_PROPERTY** -> gameplay.states.OnlineState.account (Runtime property descriptor)
- gameplay.states.OnlineState - **DECLARES_METHOD** -> gameplay.states.OnlineState.configure (Runtime class dictionary)
- gameplay.states.OnlineState - **DECLARES_PROPERTY** -> gameplay.states.OnlineState.avatar (Runtime property descriptor)
- gameplay.states - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gameplay.states.AvatarState - **INHERITS** -> frameworks_common.state_machine.states.State (Runtime class __bases__)
- gameplay.states.AvatarState - **DECLARES_METHOD** -> gameplay.states.AvatarState.configure (Runtime class dictionary)
- gameplay.states.AvatarState - **DECLARES_PROPERTY** -> gameplay.states.AvatarState.exiting (Runtime property descriptor)
- gameplay.states.AvatarState - **DECLARES_PROPERTY** -> gameplay.states.AvatarState.arenaInfo (Runtime property descriptor)
- gameplay.states.AvatarState - **DECLARES_PROPERTY** -> gameplay.states.AvatarState.showGUI (Runtime property descriptor)
- gameplay.states.AvatarState - **DECLARES_PROPERTY** -> gameplay.states.AvatarState.entering (Runtime property descriptor)
- gameplay.states.AvatarState - **DECLARES_PROPERTY** -> gameplay.states.AvatarState.arenaLoaded (Runtime property descriptor)
- gameplay.states - **IMPORTS** -> typing (Runtime module namespace reference)
- gameplay.states - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gameplay.states - **IMPORTS** -> gui.game_loading.loading (Runtime module namespace reference)
- gameplay.states.PlayerEventID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gameplay.states - **IMPORTS** -> persistent_data_cache (Runtime module namespace reference)
- gameplay.states.BlockingState - **INHERITS** -> frameworks_common.state_machine.states.State (Runtime class __bases__)
- gameplay.states.BlockingState - **INHERITS** -> gameplay.blockers.BlockingStateMixin (Runtime class __bases__)
- gameplay.states.BlockingState - **DECLARES_METHOD** -> gameplay.states.BlockingState.clear (Runtime class dictionary)
- gameplay.states - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gameplay.states.SyncingProgress - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gameplay.states.SyncingProgress - **DECLARES_METHOD** -> gameplay.states.SyncingProgress._member_type_ (Runtime class dictionary)