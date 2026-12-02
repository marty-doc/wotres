# story_mode.gui.impl.battle.prebattle_window

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/story_mode.gui.impl.battle.prebattle_window
- **Objects:** 185
- **Updated:** 2026-12-02 11:22:54

## Objects

### story_mode.gui.impl.battle.prebattle_window

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/client/story_mode/gui/impl/battle/prebattle_window.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 46, 
  "attribute_names": [
    "BaseWaitQueueView", 
    "BattleReplay", 
    "BigWorld", 
    "DestroyWindowOnDisconnectMixin", 
    "GAMEMODE_GROUP", 
    "GAMEMODE_STATE", 
    "IAppLoader", 
    "IArenaLoadController", 
    "IBattleSessionProvider", 
    "IGuiLoader", 
    "IStoryModeController", 
    "LOGGER_NAME", 
    "LogButtons", 
    "LogWindows", 
    "MissionWindowLogger", 
    "PrebattleView", 
    "PrebattleWindow", 
    "PrebattleWindowViewModel", 
    "R", 
    "SoundGroups", 
    "UseStoryModeFading", 
    "VIEW_ALIAS", 
    "ViewSettings", 
    "WWISE", 
    "WindowFlags", 
    "WindowImpl", 
    "_hideCursor", 
    "_logger", 
    "absolute_import", 
    "app_getter", 
    "avatar_getter", 
    "dependency", 
    "getLogger", 
    "getLoreSettings", 
    "getOpenedPrebattleView", 
    "loading", 
    "partial", 
    "sendViewLoadedEvent", 
    "showQueueWindow", 
    "typing"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.BaseWaitQueueView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onArenaCreated", 
    "_onLoading", 
    "_onWaitQueueTimeout", 
    "_stopTimer", 
    "_timerCallback", 
    "startWaitQueue", 
    "storyModeCtrl"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### story_mode.gui.impl.battle.prebattle_window.BaseWaitQueueView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.BaseWaitQueueView"
}

### story_mode.gui.impl.battle.prebattle_window.BaseWaitQueueView._onArenaCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.BaseWaitQueueView"
}

**Additional Topics:** Battle Logic

### story_mode.gui.impl.battle.prebattle_window.BaseWaitQueueView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.BaseWaitQueueView"
}

### story_mode.gui.impl.battle.prebattle_window.BaseWaitQueueView._onWaitQueueTimeout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.BaseWaitQueueView"
}

### story_mode.gui.impl.battle.prebattle_window.BaseWaitQueueView._stopTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.BaseWaitQueueView"
}

### story_mode.gui.impl.battle.prebattle_window.BaseWaitQueueView.startWaitQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.BaseWaitQueueView"
}

### story_mode.gui.impl.battle.prebattle_window.DestroyWindowOnDisconnectMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_DestroyWindowOnDisconnectMixin__disconnectHandler", 
    "_finalize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Damage and Destruction, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.DestroyWindowOnDisconnectMixin._DestroyWindowOnDisconnectMixin__disconnectHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.DestroyWindowOnDisconnectMixin"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Damage and Destruction, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.DestroyWindowOnDisconnectMixin._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.DestroyWindowOnDisconnectMixin"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Damage and Destruction, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.GAMEMODE_GROUP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

STATE_gamemode

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.GAMEMODE_STATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

STATE_gamemode_story_mode

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IAppLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "attachCursor", 
    "changeSpace", 
    "createBattle", 
    "createLobby", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "fini", 
    "getApp", 
    "getAppStateID", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getSpaceID", 
    "getWaitingWorker", 
    "handleKey", 
    "init", 
    "onGUIInitialized", 
    "onGUISpaceBeforeEnter", 
    "onGUISpaceEntered", 
    "onGUISpaceLeft", 
    "showLobby", 
    "switchAccountEntity", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IAppLoader.attachCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IAppLoader"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IAppLoader.changeSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IAppLoader"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IAppLoader.createBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IAppLoader"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IAppLoader.createLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IAppLoader"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IAppLoader.destroyBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IAppLoader"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Damage and Destruction

### story_mode.gui.impl.battle.prebattle_window.IAppLoader.destroyLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IAppLoader"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Damage and Destruction

### story_mode.gui.impl.battle.prebattle_window.IAppLoader.detachCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IAppLoader"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IAppLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IAppLoader"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IAppLoader.getApp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IAppLoader"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IAppLoader.getAppStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IAppLoader"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IAppLoader.getDefBattleApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IAppLoader"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IAppLoader.getDefLobbyApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IAppLoader"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IAppLoader.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IAppLoader"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, BigWorld Engine, Crew and Skills

### story_mode.gui.impl.battle.prebattle_window.IAppLoader.getWaitingWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IAppLoader"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IAppLoader.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IAppLoader"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IAppLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IAppLoader"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IAppLoader.showLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IAppLoader"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IAppLoader.switchAccountEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IAppLoader"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, BigWorld Engine, Crew and Skills

### story_mode.gui.impl.battle.prebattle_window.IAppLoader.syncCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IAppLoader"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Crew and Skills

### story_mode.gui.impl.battle.prebattle_window.IArenaLoadController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "arenaLoadCompleted", 
    "getCtrlScope", 
    "spaceLoadCompleted", 
    "spaceLoadStarted", 
    "updateSpaceLoadProgress"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaController"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IArenaLoadController.arenaLoadCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IArenaLoadController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IArenaLoadController.getCtrlScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IArenaLoadController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IArenaLoadController.spaceLoadCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IArenaLoadController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IArenaLoadController.spaceLoadStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IArenaLoadController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IArenaLoadController.updateSpaceLoadProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, progress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IArenaLoadController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider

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

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Damage and Destruction, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider"
}

### story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Social Features and Communication

### story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Controls and Input

### story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Security and Validation

### story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Replays and Battle Recording

### story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider"
}

### story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider"
}

### story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider"
}

### story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Damage and Destruction, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Visual Effects, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IGuiLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IGuiLoader"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IGuiLoader"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IGuiLoader"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IGuiLoader"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IGuiLoader"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IGuiLoader"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IGuiLoader"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IGuiLoader"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IGuiLoader"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IGuiLoader"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IGuiLoader"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 46, 
  "attribute_names": [
    "awardShown", 
    "chooseSelectedMissionId", 
    "exitQueue", 
    "filterMissions", 
    "getFirstMission", 
    "getNextMission", 
    "goToBattle", 
    "goToHangar", 
    "goToQueue", 
    "isAnyTaskNotCompleted", 
    "isEnabled", 
    "isEventEntryPointVisible", 
    "isEventMissionSuitable", 
    "isFirstTaskNotCompleted", 
    "isInPrb", 
    "isMissionCompleted", 
    "isMissionLocked", 
    "isMissionTaskCompleted", 
    "isNewNeededForNewbies", 
    "isNewbieGuidanceNeeded", 
    "isOnboarding", 
    "isQuittingBattle", 
    "isSelectedMissionLocked", 
    "isSelectedMissionOnboarding", 
    "isShowActiveModeState", 
    "missions", 
    "needToShowAward", 
    "newMissionIdForNewbies", 
    "onMissionsConfigUpdated", 
    "onOutroVideoComplete", 
    "onSettingsUpdated", 
    "onSyncDataUpdated", 
    "popMissionProgressDiff", 
    "popWaitingToBeShownAwardData", 
    "quitBattle", 
    "selectedMissionId", 
    "setNewForNewbiesSeen", 
    "settings", 
    "startBattleMusic", 
    "startMusic", 
    "stopBattleMusic", 
    "stopMusic", 
    "storyModeInfoPageKey", 
    "switchPrb"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.awardShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.chooseSelectedMissionId

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.exitQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.filterMissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.getFirstMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.getNextMission

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.goToBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.goToHangar

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.goToQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.isAnyTaskNotCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.isEventEntryPointVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.isEventMissionSuitable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.isFirstTaskNotCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.isInPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.isMissionCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.isMissionLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mission)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.isMissionTaskCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId, taskId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.isNewNeededForNewbies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.isNewbieGuidanceNeeded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.isOnboarding

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.isQuittingBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.isSelectedMissionLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.isSelectedMissionOnboarding

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.isShowActiveModeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.missions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.needToShowAward

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.newMissionIdForNewbies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.onOutroVideoComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.popMissionProgressDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, missionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.popWaitingToBeShownAwardData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.quitBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.selectedMissionId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.setNewForNewbiesSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.startBattleMusic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Battle Modes and Scenarios, Entities and Components

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.startMusic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Battle Modes and Scenarios, Entities and Components

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.stopBattleMusic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Battle Modes and Scenarios, Entities and Components

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.stopMusic

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController"
}

**Additional Topics:** Sound and Audio, Battle Logic, Battle Modes and Scenarios, Entities and Components

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.storyModeInfoPageKey

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.IStoryModeController.switchPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.IStoryModeController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.LOGGER_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

story_mode

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Logging and Diagnostics

### story_mode.gui.impl.battle.prebattle_window.LogButtons

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "ABOUT", 
    "APPLY", 
    "BATTLE", 
    "CLOSE", 
    "CONTINUE", 
    "GARAGE", 
    "HELP", 
    "INFO", 
    "OK", 
    "QUIT", 
    "RESTART_BATTLE", 
    "SELECT", 
    "SETTINGS", 
    "SKIP", 
    "SUBMIT", 
    "TAB", 
    "TAB_SECTION", 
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

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.LogButtons._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.LogButtons"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.LogWindows

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "COMPLETED_TASKS_WARNING", 
    "CONGRATULATIONS", 
    "ENTRY_POINT", 
    "ENTRY_POINT_EVENT", 
    "ENTRY_POINT_TOOLTIP", 
    "ENTRY_POINT_TOOLTIP_EVENT", 
    "EPILOGUE", 
    "ESCAPE_MENU", 
    "EVENT_WELCOME", 
    "HELP", 
    "INFO_PAGE", 
    "INTRO_VIDEO", 
    "MISSION_SELECTION", 
    "MODE_SELECTOR_CARD", 
    "NEWBIE_ADVERTISING", 
    "OUTRO_VIDEO", 
    "POST_BATTLE", 
    "PRE_BATTLE", 
    "QUEUE", 
    "SETTINGS_MENU", 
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

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### story_mode.gui.impl.battle.prebattle_window.LogWindows._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.LogWindows"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### story_mode.gui.impl.battle.prebattle_window.MissionWindowLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "logOpen"
  ], 
  "bases": [
    "story_mode.uilogging.story_mode.loggers.WindowLogger"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Logging and Diagnostics

### story_mode.gui.impl.battle.prebattle_window.MissionWindowLogger.logOpen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.MissionWindowLogger"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Logging and Diagnostics

### story_mode.gui.impl.battle.prebattle_window.PrebattleView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "LAYOUT_ID", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_gotoBattleHandler", 
    "_missionLoreSettings", 
    "_onLoaded", 
    "_onLoading", 
    "_onWaitQueueTimeout", 
    "_sessionProvider", 
    "_storyModeCtrl", 
    "_uiLogger", 
    "app", 
    "arenaLoadCompleted", 
    "missionId", 
    "restart", 
    "spaceLoadCompleted", 
    "viewModel"
  ], 
  "bases": [
    "story_mode.gui.impl.base_queue_view.BaseWaitQueueView", 
    "gui.battle_control.arena_info.interfaces.IArenaLoadController"
  ]
}

### story_mode.gui.impl.battle.prebattle_window.PrebattleView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.PrebattleView"
}

### story_mode.gui.impl.battle.prebattle_window.PrebattleView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.PrebattleView"
}

### story_mode.gui.impl.battle.prebattle_window.PrebattleView._gotoBattleHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.PrebattleView"
}

### story_mode.gui.impl.battle.prebattle_window.PrebattleView._onLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.PrebattleView"
}

### story_mode.gui.impl.battle.prebattle_window.PrebattleView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.PrebattleView"
}

### story_mode.gui.impl.battle.prebattle_window.PrebattleView._onWaitQueueTimeout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.PrebattleView"
}

### story_mode.gui.impl.battle.prebattle_window.PrebattleView.app

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.PrebattleView"
}

### story_mode.gui.impl.battle.prebattle_window.PrebattleView.arenaLoadCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.PrebattleView"
}

**Additional Topics:** Battle Logic

### story_mode.gui.impl.battle.prebattle_window.PrebattleView.restart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.PrebattleView"
}

### story_mode.gui.impl.battle.prebattle_window.PrebattleView.spaceLoadCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.PrebattleView"
}

### story_mode.gui.impl.battle.prebattle_window.PrebattleView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.PrebattleView"
}

### story_mode.gui.impl.battle.prebattle_window.PrebattleWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "story_mode.gui.impl.mixins.DestroyWindowOnDisconnectMixin", 
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.PrebattleWindowViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getIsLoading", 
    "getMissionNumber", 
    "onGotoBattle", 
    "onLoaded", 
    "setIsLoading", 
    "setMissionNumber"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### story_mode.gui.impl.battle.prebattle_window.PrebattleWindowViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.PrebattleWindowViewModel"
}

### story_mode.gui.impl.battle.prebattle_window.PrebattleWindowViewModel.getIsLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.PrebattleWindowViewModel"
}

### story_mode.gui.impl.battle.prebattle_window.PrebattleWindowViewModel.getMissionNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.PrebattleWindowViewModel"
}

### story_mode.gui.impl.battle.prebattle_window.PrebattleWindowViewModel.setIsLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.PrebattleWindowViewModel"
}

### story_mode.gui.impl.battle.prebattle_window.PrebattleWindowViewModel.setMissionNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.PrebattleWindowViewModel"
}

### story_mode.gui.impl.battle.prebattle_window.R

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

**Additional Topics:** XML and Game Configuration, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.UseStoryModeFading

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_fadeManager"
  ], 
  "bases": [
    "gui.impl.common.fade_manager.UseFading"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.VIEW_ALIAS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 234, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

### story_mode.gui.impl.battle.prebattle_window.ViewSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### story_mode.gui.impl.battle.prebattle_window.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.ViewSettings"
}

### story_mode.gui.impl.battle.prebattle_window.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.ViewSettings"
}

### story_mode.gui.impl.battle.prebattle_window.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.ViewSettings"
}

### story_mode.gui.impl.battle.prebattle_window.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.ViewSettings"
}

### story_mode.gui.impl.battle.prebattle_window.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.ViewSettings"
}

### story_mode.gui.impl.battle.prebattle_window.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.ViewSettings"
}

### story_mode.gui.impl.battle.prebattle_window.WindowFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "APP_MODAL", 
    "CONTEXT_MENU", 
    "DIALOG", 
    "DROP_DOWN", 
    "GLOBAL_WINDOW", 
    "MAIN_WINDOW", 
    "POP_OVER", 
    "SERVICE_WINDOW", 
    "SURFACE", 
    "TOOLTIP", 
    "UNDEFINED", 
    "WAITING", 
    "WINDOW", 
    "WINDOW_FULLSCREEN", 
    "WINDOW_MAXIMIZED", 
    "WINDOW_MINIMIZED", 
    "WINDOW_MODAL", 
    "WINDOW_MODALITY_MASK", 
    "WINDOW_STATE_MASK", 
    "WINDOW_TYPE_MASK"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.WindowImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_onClosed", 
    "_onDecoratorReady", 
    "_onDecoratorReleased", 
    "_onMinimize", 
    "area", 
    "cascade", 
    "center", 
    "gui", 
    "move", 
    "windowModel"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.WindowImpl._onClosed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.WindowImpl"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.WindowImpl._onDecoratorReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.WindowImpl"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Python API and Object Model

### story_mode.gui.impl.battle.prebattle_window.WindowImpl._onDecoratorReleased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.WindowImpl"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Python API and Object Model

### story_mode.gui.impl.battle.prebattle_window.WindowImpl._onMinimize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.WindowImpl"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.WindowImpl.area

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.WindowImpl"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.WindowImpl.cascade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.WindowImpl"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.WindowImpl.center

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.WindowImpl"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.WindowImpl.move

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.WindowImpl"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.WindowImpl.windowModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "story_mode.gui.impl.battle.prebattle_window.WindowImpl"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window._hideCursor

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window._logger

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

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Logging and Diagnostics

### story_mode.gui.impl.battle.prebattle_window.app_getter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "appLoader"
  ], 
  "bases": [
    "__builtin__.property"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.getLogger

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Logging and Diagnostics

### story_mode.gui.impl.battle.prebattle_window.getLoreSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### story_mode.gui.impl.battle.prebattle_window.getOpenedPrebattleView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### story_mode.gui.impl.battle.prebattle_window.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### story_mode.gui.impl.battle.prebattle_window.sendViewLoadedEvent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (layoutID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### story_mode.gui.impl.battle.prebattle_window.showQueueWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (isSkipButtonVisible=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Matchmaker and Matchmaking

## Relationships

- story_mode.gui.impl.battle.prebattle_window.MissionWindowLogger - **INHERITS** -> story_mode.uilogging.story_mode.loggers.WindowLogger (Runtime class __bases__)
- story_mode.gui.impl.battle.prebattle_window.MissionWindowLogger - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.MissionWindowLogger.logOpen (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- story_mode.gui.impl.battle.prebattle_window.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.impl.battle.prebattle_window.UseStoryModeFading - **INHERITS** -> gui.impl.common.fade_manager.UseFading (Runtime class __bases__)
- story_mode.gui.impl.battle.prebattle_window - **IMPORTS** -> WWISE (Runtime module namespace reference)
- story_mode.gui.impl.battle.prebattle_window.app_getter - **INHERITS** -> __builtin__.property (Runtime class __bases__)
- story_mode.gui.impl.battle.prebattle_window.BaseWaitQueueView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- story_mode.gui.impl.battle.prebattle_window.BaseWaitQueueView - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.BaseWaitQueueView._finalize (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.BaseWaitQueueView - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.BaseWaitQueueView._onLoading (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.BaseWaitQueueView - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.BaseWaitQueueView._onWaitQueueTimeout (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.BaseWaitQueueView - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.BaseWaitQueueView._onArenaCreated (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.BaseWaitQueueView - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.BaseWaitQueueView._stopTimer (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.BaseWaitQueueView - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.BaseWaitQueueView.startWaitQueue (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- story_mode.gui.impl.battle.prebattle_window.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- story_mode.gui.impl.battle.prebattle_window.ViewSettings - **DECLARES_PROPERTY** -> story_mode.gui.impl.battle.prebattle_window.ViewSettings.sharedLayoutID (Runtime property descriptor)
- story_mode.gui.impl.battle.prebattle_window.ViewSettings - **DECLARES_PROPERTY** -> story_mode.gui.impl.battle.prebattle_window.ViewSettings.layoutID (Runtime property descriptor)
- story_mode.gui.impl.battle.prebattle_window.ViewSettings - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.ViewSettings.clear (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.ViewSettings - **DECLARES_PROPERTY** -> story_mode.gui.impl.battle.prebattle_window.ViewSettings.flags (Runtime property descriptor)
- story_mode.gui.impl.battle.prebattle_window.ViewSettings - **DECLARES_PROPERTY** -> story_mode.gui.impl.battle.prebattle_window.ViewSettings.proxy (Runtime property descriptor)
- story_mode.gui.impl.battle.prebattle_window.ViewSettings - **DECLARES_PROPERTY** -> story_mode.gui.impl.battle.prebattle_window.ViewSettings.model (Runtime property descriptor)
- story_mode.gui.impl.battle.prebattle_window.IArenaLoadController - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaController (Runtime class __bases__)
- story_mode.gui.impl.battle.prebattle_window.IArenaLoadController - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IArenaLoadController.spaceLoadStarted (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IArenaLoadController - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IArenaLoadController.getCtrlScope (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IArenaLoadController - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IArenaLoadController.arenaLoadCompleted (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IArenaLoadController - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IArenaLoadController.spaceLoadCompleted (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IArenaLoadController - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IArenaLoadController.updateSpaceLoadProgress (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.WindowImpl - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- story_mode.gui.impl.battle.prebattle_window.WindowImpl - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.WindowImpl._onClosed (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.WindowImpl - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.WindowImpl._onMinimize (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.WindowImpl - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.WindowImpl.center (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.WindowImpl - **DECLARES_PROPERTY** -> story_mode.gui.impl.battle.prebattle_window.WindowImpl.area (Runtime property descriptor)
- story_mode.gui.impl.battle.prebattle_window.WindowImpl - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.WindowImpl.move (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.WindowImpl - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.WindowImpl.cascade (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.WindowImpl - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.WindowImpl - **DECLARES_PROPERTY** -> story_mode.gui.impl.battle.prebattle_window.WindowImpl.windowModel (Runtime property descriptor)
- story_mode.gui.impl.battle.prebattle_window.WindowImpl - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.WindowImpl._onDecoratorReady (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.WindowFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- story_mode.gui.impl.battle.prebattle_window.LogButtons - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- story_mode.gui.impl.battle.prebattle_window.LogButtons - **INHERITS** -> enum.Enum (Runtime class __bases__)
- story_mode.gui.impl.battle.prebattle_window.LogButtons - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.LogButtons._member_type_ (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.impl.battle.prebattle_window.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IAppLoader.changeSpace (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IAppLoader.getWaitingWorker (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IAppLoader.createBattle (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IAppLoader.switchAccountEntity (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IAppLoader.attachCursor (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IAppLoader.getAppStateID (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IAppLoader.fini (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IAppLoader.createLobby (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IAppLoader.detachCursor (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IAppLoader.showLobby (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IAppLoader.getSpaceID (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IAppLoader.syncCursor (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IAppLoader.destroyLobby (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IAppLoader.getDefBattleApp (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IAppLoader.init (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IAppLoader.getApp (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IAppLoader.handleKey (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IAppLoader - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IAppLoader.destroyBattle (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- story_mode.gui.impl.battle.prebattle_window.PrebattleView - **INHERITS** -> story_mode.gui.impl.base_queue_view.BaseWaitQueueView (Runtime class __bases__)
- story_mode.gui.impl.battle.prebattle_window.PrebattleView - **INHERITS** -> gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)
- story_mode.gui.impl.battle.prebattle_window.PrebattleView - **DECLARES_PROPERTY** -> story_mode.gui.impl.battle.prebattle_window.PrebattleView.viewModel (Runtime property descriptor)
- story_mode.gui.impl.battle.prebattle_window.PrebattleView - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.PrebattleView._finalize (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.PrebattleView - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.PrebattleView._onWaitQueueTimeout (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.PrebattleView - **DECLARES_PROPERTY** -> story_mode.gui.impl.battle.prebattle_window.PrebattleView.app (Runtime property descriptor)
- story_mode.gui.impl.battle.prebattle_window.PrebattleView - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.PrebattleView.spaceLoadCompleted (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.PrebattleView - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.PrebattleView.arenaLoadCompleted (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.PrebattleView - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.PrebattleView._getEvents (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.PrebattleView - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.PrebattleView._onLoading (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.PrebattleView - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.PrebattleView.restart (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.PrebattleView - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.PrebattleView._gotoBattleHandler (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.PrebattleView - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.PrebattleView._onLoaded (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)
- story_mode.gui.impl.battle.prebattle_window.LogWindows - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- story_mode.gui.impl.battle.prebattle_window.LogWindows - **INHERITS** -> enum.Enum (Runtime class __bases__)
- story_mode.gui.impl.battle.prebattle_window.LogWindows - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.LogWindows._member_type_ (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.impl.battle.prebattle_window.IStoryModeController.isSelectedMissionOnboarding (Runtime property descriptor)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IStoryModeController.isAnyTaskNotCompleted (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IStoryModeController.exitQueue (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IStoryModeController.isNewNeededForNewbies (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IStoryModeController.popMissionProgressDiff (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IStoryModeController.goToQueue (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IStoryModeController.stopMusic (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IStoryModeController.isSelectedMissionLocked (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IStoryModeController.isEnabled (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IStoryModeController.isMissionCompleted (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IStoryModeController.isEventEntryPointVisible (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IStoryModeController.startBattleMusic (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IStoryModeController.isNewbieGuidanceNeeded (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IStoryModeController.quitBattle (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IStoryModeController.startMusic (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IStoryModeController.awardShown (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IStoryModeController.onOutroVideoComplete (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IStoryModeController.stopBattleMusic (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IStoryModeController.isMissionLocked (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IStoryModeController.filterMissions (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.impl.battle.prebattle_window.IStoryModeController.newMissionIdForNewbies (Runtime property descriptor)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IStoryModeController.getNextMission (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IStoryModeController.isInPrb (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IStoryModeController.isEventMissionSuitable (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IStoryModeController.getFirstMission (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IStoryModeController.setNewForNewbiesSeen (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IStoryModeController.isMissionTaskCompleted (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.impl.battle.prebattle_window.IStoryModeController.isOnboarding (Runtime property descriptor)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IStoryModeController.isFirstTaskNotCompleted (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.impl.battle.prebattle_window.IStoryModeController.needToShowAward (Runtime property descriptor)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.impl.battle.prebattle_window.IStoryModeController.missions (Runtime property descriptor)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.impl.battle.prebattle_window.IStoryModeController.isQuittingBattle (Runtime property descriptor)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IStoryModeController.popWaitingToBeShownAwardData (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.impl.battle.prebattle_window.IStoryModeController.selectedMissionId (Runtime property descriptor)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IStoryModeController.goToHangar (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.impl.battle.prebattle_window.IStoryModeController.settings (Runtime property descriptor)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController - **DECLARES_PROPERTY** -> story_mode.gui.impl.battle.prebattle_window.IStoryModeController.storyModeInfoPageKey (Runtime property descriptor)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IStoryModeController.chooseSelectedMissionId (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IStoryModeController.goToBattle (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IStoryModeController.switchPrb (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IStoryModeController - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IStoryModeController.isShowActiveModeState (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window - **IMPORTS** -> gui.game_loading.loading (Runtime module namespace reference)
- story_mode.gui.impl.battle.prebattle_window.DestroyWindowOnDisconnectMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.impl.battle.prebattle_window.DestroyWindowOnDisconnectMixin - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.DestroyWindowOnDisconnectMixin._DestroyWindowOnDisconnectMixin__disconnectHandler (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.DestroyWindowOnDisconnectMixin - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.DestroyWindowOnDisconnectMixin._finalize (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.PrebattleWindowViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- story_mode.gui.impl.battle.prebattle_window.PrebattleWindowViewModel - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.PrebattleWindowViewModel._initialize (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.PrebattleWindowViewModel - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.PrebattleWindowViewModel.getIsLoading (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.PrebattleWindowViewModel - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.PrebattleWindowViewModel.getMissionNumber (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.PrebattleWindowViewModel - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.PrebattleWindowViewModel.setIsLoading (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.PrebattleWindowViewModel - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.PrebattleWindowViewModel.setMissionNumber (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.PrebattleWindow - **INHERITS** -> story_mode.gui.impl.mixins.DestroyWindowOnDisconnectMixin (Runtime class __bases__)
- story_mode.gui.impl.battle.prebattle_window.PrebattleWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- story_mode.gui.impl.battle.prebattle_window - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- story_mode.gui.impl.battle.prebattle_window - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- story_mode.gui.impl.battle.prebattle_window - **IMPORTS** -> typing (Runtime module namespace reference)
- story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider - **DECLARES_PROPERTY** -> story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.dynamic (Runtime property descriptor)
- story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider - **DECLARES_PROPERTY** -> story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.battleCache (Runtime property descriptor)
- story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider - **DECLARES_PROPERTY** -> story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.start (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.exit (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider - **DECLARES_PROPERTY** -> story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.stop (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider - **DECLARES_PROPERTY** -> story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.shared (Runtime property descriptor)
- story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider - **DECLARES_PROPERTY** -> story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.invitations (Runtime property descriptor)
- story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.getCtx (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.gui.impl.battle.prebattle_window.IGuiLoader - **DECLARES_PROPERTY** -> story_mode.gui.impl.battle.prebattle_window.IGuiLoader.entitiesFactory (Runtime property descriptor)
- story_mode.gui.impl.battle.prebattle_window.IGuiLoader - **DECLARES_PROPERTY** -> story_mode.gui.impl.battle.prebattle_window.IGuiLoader.scale (Runtime property descriptor)
- story_mode.gui.impl.battle.prebattle_window.IGuiLoader - **DECLARES_PROPERTY** -> story_mode.gui.impl.battle.prebattle_window.IGuiLoader.resourceManager (Runtime property descriptor)
- story_mode.gui.impl.battle.prebattle_window.IGuiLoader - **DECLARES_PROPERTY** -> story_mode.gui.impl.battle.prebattle_window.IGuiLoader.uiLogger (Runtime property descriptor)
- story_mode.gui.impl.battle.prebattle_window.IGuiLoader - **DECLARES_PROPERTY** -> story_mode.gui.impl.battle.prebattle_window.IGuiLoader.formatters (Runtime property descriptor)
- story_mode.gui.impl.battle.prebattle_window.IGuiLoader - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IGuiLoader.fini (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IGuiLoader - **DECLARES_METHOD** -> story_mode.gui.impl.battle.prebattle_window.IGuiLoader.init (Runtime class dictionary)
- story_mode.gui.impl.battle.prebattle_window.IGuiLoader - **DECLARES_PROPERTY** -> story_mode.gui.impl.battle.prebattle_window.IGuiLoader.layoutManager (Runtime property descriptor)
- story_mode.gui.impl.battle.prebattle_window.IGuiLoader - **DECLARES_PROPERTY** -> story_mode.gui.impl.battle.prebattle_window.IGuiLoader.windowsManager (Runtime property descriptor)
- story_mode.gui.impl.battle.prebattle_window.IGuiLoader - **DECLARES_PROPERTY** -> story_mode.gui.impl.battle.prebattle_window.IGuiLoader.systemLocale (Runtime property descriptor)
- story_mode.gui.impl.battle.prebattle_window.IGuiLoader - **DECLARES_PROPERTY** -> story_mode.gui.impl.battle.prebattle_window.IGuiLoader.tutorial (Runtime property descriptor)
- story_mode.gui.impl.battle.prebattle_window - **IMPORTS** -> BigWorld (Runtime module namespace reference)