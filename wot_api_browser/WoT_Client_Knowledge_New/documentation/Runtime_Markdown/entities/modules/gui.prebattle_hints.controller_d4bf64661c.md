# gui.prebattle_hints.controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.prebattle_hints.controller
- **Objects:** 93
- **Updated:** 2026-12-02 11:15:51

## Objects

### gui.prebattle_hints.controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prebattle_hints/controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "BaseHintModel", 
    "DefaultControlStrategy", 
    "EVENT_BUS_SCOPE", 
    "Event", 
    "GameplayStateID", 
    "IBattleSessionProvider", 
    "IGameplayLogic", 
    "IPrebattleHintsControlStrategy", 
    "IPrebattleHintsController", 
    "PrebattleHintsController", 
    "SoftException", 
    "_logger", 
    "configSchema", 
    "dependency", 
    "events", 
    "g_eventBus", 
    "getInstance", 
    "getLogger", 
    "importlib", 
    "random", 
    "showPrebattleHintsWindow", 
    "typing"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.prebattle_hints.controller.BaseHintModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_VIEW_CLASS_DELIMITER", 
    "_reprArgs", 
    "hintType", 
    "isEnabledFor", 
    "splitViewClass", 
    "viewClass"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.prebattle_hints.controller.BaseHintModel._reprArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.controller.BaseHintModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.prebattle_hints.controller.BaseHintModel.isEnabledFor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.controller.BaseHintModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.prebattle_hints.controller.BaseHintModel.splitViewClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.controller.BaseHintModel"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.prebattle_hints.controller.DefaultControlStrategy

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getHintToShow", 
    "hasHintToShow", 
    "onShowHintsWindowSuccess"
  ], 
  "bases": [
    "skeletons.gui.prebattle_hints.controller.IPrebattleHintsControlStrategy"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.prebattle_hints.controller.DefaultControlStrategy.getHintToShow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.controller.DefaultControlStrategy"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.prebattle_hints.controller.DefaultControlStrategy.hasHintToShow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.controller.DefaultControlStrategy"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.prebattle_hints.controller.DefaultControlStrategy.onShowHintsWindowSuccess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.controller.DefaultControlStrategy"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Platform and System Integration

### gui.prebattle_hints.controller.EVENT_BUS_SCOPE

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.prebattle_hints.controller.Event

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.prebattle_hints.controller.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.controller.Event"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.prebattle_hints.controller.GameplayStateID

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.prebattle_hints.controller.IBattleSessionProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.prebattle_hints.controller.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.prebattle_hints.controller.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.prebattle_hints.controller.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.controller.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.prebattle_hints.controller.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prebattle_hints.controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.prebattle_hints.controller.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prebattle_hints.controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.prebattle_hints.controller.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prebattle_hints.controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.prebattle_hints.controller.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.prebattle_hints.controller.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.prebattle_hints.controller.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.prebattle_hints.controller.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.prebattle_hints.controller.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.prebattle_hints.controller.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Controls and Input

### gui.prebattle_hints.controller.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### gui.prebattle_hints.controller.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prebattle_hints.controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.prebattle_hints.controller.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prebattle_hints.controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.prebattle_hints.controller.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.prebattle_hints.controller.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.controller.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.prebattle_hints.controller.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.controller.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.prebattle_hints.controller.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.prebattle_hints.controller.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.controller.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.prebattle_hints.controller.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.prebattle_hints.controller.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.prebattle_hints.controller.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.prebattle_hints.controller.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.prebattle_hints.controller.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prebattle_hints.controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.prebattle_hints.controller.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.prebattle_hints.controller.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.prebattle_hints.controller.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.prebattle_hints.controller.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.prebattle_hints.controller.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.prebattle_hints.controller.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.prebattle_hints.controller.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.prebattle_hints.controller.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.prebattle_hints.controller.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.controller.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, User Interface

### gui.prebattle_hints.controller.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.controller.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### gui.prebattle_hints.controller.IGameplayLogic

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.prebattle_hints.controller.IGameplayLogic.addOneshotObserver

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.controller.IGameplayLogic"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.prebattle_hints.controller.IGameplayLogic.addStateEnterBlocker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.controller.IGameplayLogic"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.prebattle_hints.controller.IGameplayLogic.addStateExitBlocker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.controller.IGameplayLogic"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.prebattle_hints.controller.IGameplayLogic.addStateObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, observer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.controller.IGameplayLogic"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.prebattle_hints.controller.IGameplayLogic.goToLoginByDisconnectRQ

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.controller.IGameplayLogic"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.prebattle_hints.controller.IGameplayLogic.goToLoginByError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.controller.IGameplayLogic"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.prebattle_hints.controller.IGameplayLogic.goToLoginByEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.controller.IGameplayLogic"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.prebattle_hints.controller.IGameplayLogic.goToLoginByKick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.controller.IGameplayLogic"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.prebattle_hints.controller.IGameplayLogic.goToLoginByRQ

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.controller.IGameplayLogic"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.prebattle_hints.controller.IGameplayLogic.postStateEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.controller.IGameplayLogic"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.prebattle_hints.controller.IGameplayLogic.quitFromGame

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.controller.IGameplayLogic"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.prebattle_hints.controller.IGameplayLogic.removeStateObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, observer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.controller.IGameplayLogic"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.prebattle_hints.controller.IGameplayLogic.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.controller.IGameplayLogic"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.prebattle_hints.controller.IGameplayLogic.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.controller.IGameplayLogic"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.prebattle_hints.controller.IGameplayLogic.tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.controller.IGameplayLogic"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Timers and Scheduling

### gui.prebattle_hints.controller.IPrebattleHintsControlStrategy

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getHintToShow", 
    "hasHintToShow", 
    "onShowHintsWindowSuccess"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.prebattle_hints.controller.IPrebattleHintsControlStrategy.getHintToShow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.controller.IPrebattleHintsControlStrategy"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.prebattle_hints.controller.IPrebattleHintsControlStrategy.hasHintToShow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.controller.IPrebattleHintsControlStrategy"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.prebattle_hints.controller.IPrebattleHintsControlStrategy.onShowHintsWindowSuccess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.controller.IPrebattleHintsControlStrategy"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Platform and System Integration

### gui.prebattle_hints.controller.IPrebattleHintsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "addControlStrategy", 
    "fini", 
    "isEnabled", 
    "isEnabledForCurrentBattleSession", 
    "onShowHintsWindowSuccess", 
    "removeControlStrategy"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.prebattle_hints.controller.IPrebattleHintsController.addControlStrategy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusType, strategy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.controller.IPrebattleHintsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.prebattle_hints.controller.IPrebattleHintsController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.controller.IPrebattleHintsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.prebattle_hints.controller.IPrebattleHintsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.controller.IPrebattleHintsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.prebattle_hints.controller.IPrebattleHintsController.isEnabledForCurrentBattleSession

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.controller.IPrebattleHintsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.prebattle_hints.controller.IPrebattleHintsController.onShowHintsWindowSuccess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.controller.IPrebattleHintsController"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Platform and System Integration

### gui.prebattle_hints.controller.IPrebattleHintsController.removeControlStrategy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.controller.IPrebattleHintsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.prebattle_hints.controller.PrebattleHintsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_PrebattleHintsController__gameplayLogic", 
    "_PrebattleHintsController__getControlStrategy", 
    "_PrebattleHintsController__handleBattleLoading", 
    "_PrebattleHintsController__onBattleSessionStart", 
    "_PrebattleHintsController__onBattleSessionStop", 
    "_PrebattleHintsController__sessionProvider", 
    "_PrebattleHintsController__showHintsWindow", 
    "addControlStrategy", 
    "fini", 
    "isEnabled", 
    "isEnabledForCurrentBattleSession", 
    "onShowHintsWindowSuccess", 
    "removeControlStrategy"
  ], 
  "bases": [
    "skeletons.gui.prebattle_hints.controller.IPrebattleHintsController"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.prebattle_hints.controller.PrebattleHintsController._PrebattleHintsController__getControlStrategy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.controller.PrebattleHintsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.prebattle_hints.controller.PrebattleHintsController._PrebattleHintsController__handleBattleLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.controller.PrebattleHintsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.prebattle_hints.controller.PrebattleHintsController._PrebattleHintsController__onBattleSessionStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.controller.PrebattleHintsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.prebattle_hints.controller.PrebattleHintsController._PrebattleHintsController__onBattleSessionStop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.controller.PrebattleHintsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.prebattle_hints.controller.PrebattleHintsController._PrebattleHintsController__showHintsWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.controller.PrebattleHintsController"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### gui.prebattle_hints.controller.PrebattleHintsController.addControlStrategy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusType, strategy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.controller.PrebattleHintsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.prebattle_hints.controller.PrebattleHintsController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.controller.PrebattleHintsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.prebattle_hints.controller.PrebattleHintsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.controller.PrebattleHintsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.prebattle_hints.controller.PrebattleHintsController.isEnabledForCurrentBattleSession

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.controller.PrebattleHintsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.prebattle_hints.controller.PrebattleHintsController.onShowHintsWindowSuccess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hint)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.controller.PrebattleHintsController"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Platform and System Integration

### gui.prebattle_hints.controller.PrebattleHintsController.removeControlStrategy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusTypes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prebattle_hints.controller.PrebattleHintsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.prebattle_hints.controller.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.prebattle_hints.controller._logger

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.prebattle_hints.controller.getInstance

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.prebattle_hints.controller.getLogger

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.prebattle_hints.controller.showPrebattleHintsWindow

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

## Relationships

- gui.prebattle_hints.controller.PrebattleHintsController - **INHERITS** -> skeletons.gui.prebattle_hints.controller.IPrebattleHintsController (Runtime class __bases__)
- gui.prebattle_hints.controller.PrebattleHintsController - **DECLARES_METHOD** -> gui.prebattle_hints.controller.PrebattleHintsController._PrebattleHintsController__showHintsWindow (Runtime class dictionary)
- gui.prebattle_hints.controller.PrebattleHintsController - **DECLARES_METHOD** -> gui.prebattle_hints.controller.PrebattleHintsController._PrebattleHintsController__getControlStrategy (Runtime class dictionary)
- gui.prebattle_hints.controller.PrebattleHintsController - **DECLARES_METHOD** -> gui.prebattle_hints.controller.PrebattleHintsController.addControlStrategy (Runtime class dictionary)
- gui.prebattle_hints.controller.PrebattleHintsController - **DECLARES_METHOD** -> gui.prebattle_hints.controller.PrebattleHintsController.isEnabled (Runtime class dictionary)
- gui.prebattle_hints.controller.PrebattleHintsController - **DECLARES_METHOD** -> gui.prebattle_hints.controller.PrebattleHintsController._PrebattleHintsController__onBattleSessionStop (Runtime class dictionary)
- gui.prebattle_hints.controller.PrebattleHintsController - **DECLARES_METHOD** -> gui.prebattle_hints.controller.PrebattleHintsController.fini (Runtime class dictionary)
- gui.prebattle_hints.controller.PrebattleHintsController - **DECLARES_METHOD** -> gui.prebattle_hints.controller.PrebattleHintsController._PrebattleHintsController__onBattleSessionStart (Runtime class dictionary)
- gui.prebattle_hints.controller.PrebattleHintsController - **DECLARES_METHOD** -> gui.prebattle_hints.controller.PrebattleHintsController._PrebattleHintsController__handleBattleLoading (Runtime class dictionary)
- gui.prebattle_hints.controller.PrebattleHintsController - **DECLARES_METHOD** -> gui.prebattle_hints.controller.PrebattleHintsController.isEnabledForCurrentBattleSession (Runtime class dictionary)
- gui.prebattle_hints.controller.PrebattleHintsController - **DECLARES_METHOD** -> gui.prebattle_hints.controller.PrebattleHintsController.removeControlStrategy (Runtime class dictionary)
- gui.prebattle_hints.controller.PrebattleHintsController - **DECLARES_METHOD** -> gui.prebattle_hints.controller.PrebattleHintsController.onShowHintsWindowSuccess (Runtime class dictionary)
- gui.prebattle_hints.controller - **IMPORTS** -> random (Runtime module namespace reference)
- gui.prebattle_hints.controller - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.prebattle_hints.controller.DefaultControlStrategy - **INHERITS** -> skeletons.gui.prebattle_hints.controller.IPrebattleHintsControlStrategy (Runtime class __bases__)
- gui.prebattle_hints.controller.DefaultControlStrategy - **DECLARES_METHOD** -> gui.prebattle_hints.controller.DefaultControlStrategy.getHintToShow (Runtime class dictionary)
- gui.prebattle_hints.controller.DefaultControlStrategy - **DECLARES_METHOD** -> gui.prebattle_hints.controller.DefaultControlStrategy.hasHintToShow (Runtime class dictionary)
- gui.prebattle_hints.controller.DefaultControlStrategy - **DECLARES_METHOD** -> gui.prebattle_hints.controller.DefaultControlStrategy.onShowHintsWindowSuccess (Runtime class dictionary)
- gui.prebattle_hints.controller.IPrebattleHintsController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prebattle_hints.controller.IPrebattleHintsController - **DECLARES_METHOD** -> gui.prebattle_hints.controller.IPrebattleHintsController.fini (Runtime class dictionary)
- gui.prebattle_hints.controller.IPrebattleHintsController - **DECLARES_METHOD** -> gui.prebattle_hints.controller.IPrebattleHintsController.addControlStrategy (Runtime class dictionary)
- gui.prebattle_hints.controller.IPrebattleHintsController - **DECLARES_METHOD** -> gui.prebattle_hints.controller.IPrebattleHintsController.removeControlStrategy (Runtime class dictionary)
- gui.prebattle_hints.controller.IPrebattleHintsController - **DECLARES_METHOD** -> gui.prebattle_hints.controller.IPrebattleHintsController.isEnabled (Runtime class dictionary)
- gui.prebattle_hints.controller.IPrebattleHintsController - **DECLARES_METHOD** -> gui.prebattle_hints.controller.IPrebattleHintsController.isEnabledForCurrentBattleSession (Runtime class dictionary)
- gui.prebattle_hints.controller.IPrebattleHintsController - **DECLARES_METHOD** -> gui.prebattle_hints.controller.IPrebattleHintsController.onShowHintsWindowSuccess (Runtime class dictionary)
- gui.prebattle_hints.controller.IPrebattleHintsControlStrategy - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prebattle_hints.controller.IPrebattleHintsControlStrategy - **DECLARES_METHOD** -> gui.prebattle_hints.controller.IPrebattleHintsControlStrategy.getHintToShow (Runtime class dictionary)
- gui.prebattle_hints.controller.IPrebattleHintsControlStrategy - **DECLARES_METHOD** -> gui.prebattle_hints.controller.IPrebattleHintsControlStrategy.hasHintToShow (Runtime class dictionary)
- gui.prebattle_hints.controller.IPrebattleHintsControlStrategy - **DECLARES_METHOD** -> gui.prebattle_hints.controller.IPrebattleHintsControlStrategy.onShowHintsWindowSuccess (Runtime class dictionary)
- gui.prebattle_hints.controller.BaseHintModel - **INHERITS** -> dict2model.models.Model (Runtime class __bases__)
- gui.prebattle_hints.controller.BaseHintModel - **DECLARES_METHOD** -> gui.prebattle_hints.controller.BaseHintModel._reprArgs (Runtime class dictionary)
- gui.prebattle_hints.controller.BaseHintModel - **DECLARES_METHOD** -> gui.prebattle_hints.controller.BaseHintModel.splitViewClass (Runtime class dictionary)
- gui.prebattle_hints.controller.BaseHintModel - **DECLARES_METHOD** -> gui.prebattle_hints.controller.BaseHintModel.isEnabledFor (Runtime class dictionary)
- gui.prebattle_hints.controller.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.prebattle_hints.controller.GameplayStateID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prebattle_hints.controller - **IMPORTS** -> importlib (Runtime module namespace reference)
- gui.prebattle_hints.controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.prebattle_hints.controller - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.prebattle_hints.controller.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prebattle_hints.controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prebattle_hints.controller.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.prebattle_hints.controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prebattle_hints.controller.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.prebattle_hints.controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prebattle_hints.controller.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.prebattle_hints.controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prebattle_hints.controller.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.prebattle_hints.controller.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.prebattle_hints.controller.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.prebattle_hints.controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prebattle_hints.controller.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.prebattle_hints.controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prebattle_hints.controller.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.prebattle_hints.controller.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.prebattle_hints.controller.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.prebattle_hints.controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prebattle_hints.controller.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.prebattle_hints.controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prebattle_hints.controller.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.prebattle_hints.controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prebattle_hints.controller.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.prebattle_hints.controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prebattle_hints.controller.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.prebattle_hints.controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prebattle_hints.controller.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.prebattle_hints.controller.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.prebattle_hints.controller.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.prebattle_hints.controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prebattle_hints.controller.IBattleSessionProvider.start (Runtime class dictionary)
- gui.prebattle_hints.controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prebattle_hints.controller.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.prebattle_hints.controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prebattle_hints.controller.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.prebattle_hints.controller.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.prebattle_hints.controller.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.prebattle_hints.controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prebattle_hints.controller.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.prebattle_hints.controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prebattle_hints.controller.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.prebattle_hints.controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prebattle_hints.controller.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.prebattle_hints.controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prebattle_hints.controller.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.prebattle_hints.controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prebattle_hints.controller.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.prebattle_hints.controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prebattle_hints.controller.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.prebattle_hints.controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prebattle_hints.controller.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.prebattle_hints.controller.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.prebattle_hints.controller.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.prebattle_hints.controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prebattle_hints.controller.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.prebattle_hints.controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prebattle_hints.controller.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.prebattle_hints.controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prebattle_hints.controller.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.prebattle_hints.controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prebattle_hints.controller.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.prebattle_hints.controller.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.prebattle_hints.controller.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.prebattle_hints.controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prebattle_hints.controller.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.prebattle_hints.controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prebattle_hints.controller.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.prebattle_hints.controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prebattle_hints.controller.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.prebattle_hints.controller.IBattleSessionProvider - **DECLARES_METHOD** -> gui.prebattle_hints.controller.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.prebattle_hints.controller - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.prebattle_hints.controller.IGameplayLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prebattle_hints.controller.IGameplayLogic - **DECLARES_METHOD** -> gui.prebattle_hints.controller.IGameplayLogic.goToLoginByRQ (Runtime class dictionary)
- gui.prebattle_hints.controller.IGameplayLogic - **DECLARES_METHOD** -> gui.prebattle_hints.controller.IGameplayLogic.addOneshotObserver (Runtime class dictionary)
- gui.prebattle_hints.controller.IGameplayLogic - **DECLARES_METHOD** -> gui.prebattle_hints.controller.IGameplayLogic.quitFromGame (Runtime class dictionary)
- gui.prebattle_hints.controller.IGameplayLogic - **DECLARES_METHOD** -> gui.prebattle_hints.controller.IGameplayLogic.stop (Runtime class dictionary)
- gui.prebattle_hints.controller.IGameplayLogic - **DECLARES_METHOD** -> gui.prebattle_hints.controller.IGameplayLogic.goToLoginByEvent (Runtime class dictionary)
- gui.prebattle_hints.controller.IGameplayLogic - **DECLARES_METHOD** -> gui.prebattle_hints.controller.IGameplayLogic.goToLoginByKick (Runtime class dictionary)
- gui.prebattle_hints.controller.IGameplayLogic - **DECLARES_METHOD** -> gui.prebattle_hints.controller.IGameplayLogic.goToLoginByError (Runtime class dictionary)
- gui.prebattle_hints.controller.IGameplayLogic - **DECLARES_METHOD** -> gui.prebattle_hints.controller.IGameplayLogic.addStateExitBlocker (Runtime class dictionary)
- gui.prebattle_hints.controller.IGameplayLogic - **DECLARES_METHOD** -> gui.prebattle_hints.controller.IGameplayLogic.tick (Runtime class dictionary)
- gui.prebattle_hints.controller.IGameplayLogic - **DECLARES_METHOD** -> gui.prebattle_hints.controller.IGameplayLogic.postStateEvent (Runtime class dictionary)
- gui.prebattle_hints.controller.IGameplayLogic - **DECLARES_METHOD** -> gui.prebattle_hints.controller.IGameplayLogic.removeStateObserver (Runtime class dictionary)
- gui.prebattle_hints.controller.IGameplayLogic - **DECLARES_METHOD** -> gui.prebattle_hints.controller.IGameplayLogic.addStateEnterBlocker (Runtime class dictionary)
- gui.prebattle_hints.controller.IGameplayLogic - **DECLARES_METHOD** -> gui.prebattle_hints.controller.IGameplayLogic.start (Runtime class dictionary)
- gui.prebattle_hints.controller.IGameplayLogic - **DECLARES_METHOD** -> gui.prebattle_hints.controller.IGameplayLogic.goToLoginByDisconnectRQ (Runtime class dictionary)
- gui.prebattle_hints.controller.IGameplayLogic - **DECLARES_METHOD** -> gui.prebattle_hints.controller.IGameplayLogic.addStateObserver (Runtime class dictionary)
- gui.prebattle_hints.controller.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prebattle_hints.controller.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.prebattle_hints.controller.Event - **DECLARES_METHOD** -> gui.prebattle_hints.controller.Event.clear (Runtime class dictionary)