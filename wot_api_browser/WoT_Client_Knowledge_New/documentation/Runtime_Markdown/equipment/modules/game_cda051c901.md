# game

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/game
- **Objects:** 81
- **Updated:** 2026-12-02 11:00:03

## Objects

### game

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/game.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 84, 
  "attribute_names": [
    "Account", 
    "AreaDestructibles", 
    "BigWorld", 
    "CommandMapping", 
    "GUI", 
    "IConnectionManager", 
    "IGameplayLogic", 
    "Input", 
    "InputHandler", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "LOG_NOTE", 
    "LightingGenerationMode", 
    "MessengerEntry", 
    "MusicControllerWWISE", 
    "OfflineMode", 
    "RSSDownloader", 
    "ServiceLocator", 
    "Settings", 
    "SoundGroups", 
    "TriggersManager", 
    "VOIP", 
    "WebBrowser", 
    "abort", 
    "absolute_import", 
    "addChatMsg", 
    "autoFlushPythonLog", 
    "checkBotNet", 
    "constants", 
    "convertKeyEvent", 
    "convertMouseEvent", 
    "dependency", 
    "dialogs", 
    "expandMacros", 
    "fini", 
    "functools", 
    "g_critMemHandler", 
    "g_keyEventHandlers", 
    "g_mouseEventHandlers", 
    "g_replayCtrl", 
    "g_systemEvents", 
    "gameLoading", 
    "getAuthRealm", 
    "gui_personality", 
    "handleAxisEvent", 
    "handleInputLangChangeEvent", 
    "handleKeyEvent", 
    "handleMouseEvent", 
    "init", 
    "locale", 
    "log", 
    "onBeforeSend", 
    "onCameraChange", 
    "onChangeEnvironments", 
    "onConnected", 
    "onDisconnected", 
    "onFini", 
    "onGeometryMapped", 
    "onLoginToCellFailed", 
    "onMemoryCritical", 
    "onRecreateDevice", 
    "onRepeatKeyEvent", 
    "onStreamComplete", 
    "pdc", 
    "pickle", 
    "print_function", 
    "requestQuit", 
    "services_config", 
    "start", 
    "sys", 
    "typing", 
    "wg_async", 
    "wg_await", 
    "wg_onChunkLoad", 
    "wg_onChunkLoose", 
    "wg_playModuleDestructionAnimation", 
    "zlib"
  ]
}

### game.IConnectionManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "areaID", 
    "availableHosts", 
    "checkClientServerVersions", 
    "connectionMethod", 
    "databaseID", 
    "disconnect", 
    "initiateConnection", 
    "isAvailablePeriphery", 
    "isConnected", 
    "isDisconnected", 
    "isStandalone", 
    "lastLoginName", 
    "loginName", 
    "onConnected", 
    "onDisconnected", 
    "onKickWhileLoginReceived", 
    "onKickedFromServer", 
    "onLoggedOn", 
    "onPeripheryRoutingGroupUpdated", 
    "onQueued", 
    "onRejected", 
    "peripheryID", 
    "peripheryRoutingGroup", 
    "serverUserName", 
    "serverUserNameShort", 
    "setKickedFromServer", 
    "setLastLogin", 
    "setPeripheryRoutingGroup", 
    "stopRetryConnection", 
    "url"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Networking and Protocols

### game.IConnectionManager.areaID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "game.IConnectionManager"
}

**Additional Topics:** Networking and Protocols

### game.IConnectionManager.availableHosts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "game.IConnectionManager"
}

**Additional Topics:** Networking and Protocols

### game.IConnectionManager.checkClientServerVersions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientVersion, serverVersion)

**Attributes and Metadata (JSON):**

{
  "owner_class": "game.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Networking and Protocols

### game.IConnectionManager.connectionMethod

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "game.IConnectionManager"
}

**Additional Topics:** Networking and Protocols

### game.IConnectionManager.databaseID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "game.IConnectionManager"
}

**Additional Topics:** Networking and Protocols

### game.IConnectionManager.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "game.IConnectionManager"
}

**Additional Topics:** Networking and Protocols

### game.IConnectionManager.initiateConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, password, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "game.IConnectionManager"
}

**Additional Topics:** Networking and Protocols

### game.IConnectionManager.isAvailablePeriphery

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "game.IConnectionManager"
}

**Additional Topics:** Networking and Protocols

### game.IConnectionManager.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "game.IConnectionManager"
}

**Additional Topics:** Networking and Protocols

### game.IConnectionManager.isDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "game.IConnectionManager"
}

**Additional Topics:** Networking and Protocols

### game.IConnectionManager.isStandalone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "game.IConnectionManager"
}

**Additional Topics:** Networking and Protocols

### game.IConnectionManager.lastLoginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "game.IConnectionManager"
}

**Additional Topics:** Networking and Protocols

### game.IConnectionManager.loginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "game.IConnectionManager"
}

**Additional Topics:** Networking and Protocols

### game.IConnectionManager.peripheryID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "game.IConnectionManager"
}

**Additional Topics:** Networking and Protocols

### game.IConnectionManager.peripheryRoutingGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "game.IConnectionManager"
}

**Additional Topics:** Networking and Protocols

### game.IConnectionManager.serverUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "game.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Networking and Protocols

### game.IConnectionManager.serverUserNameShort

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "game.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Networking and Protocols, Graphics and Rendering

### game.IConnectionManager.setKickedFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "game.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Networking and Protocols

### game.IConnectionManager.setLastLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, email)

**Attributes and Metadata (JSON):**

{
  "owner_class": "game.IConnectionManager"
}

**Additional Topics:** Networking and Protocols

### game.IConnectionManager.setPeripheryRoutingGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routingGroup, availableHosts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "game.IConnectionManager"
}

**Additional Topics:** Networking and Protocols

### game.IConnectionManager.stopRetryConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "game.IConnectionManager"
}

**Additional Topics:** Networking and Protocols

### game.IConnectionManager.url

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "game.IConnectionManager"
}

**Additional Topics:** Networking and Protocols

### game.IGameplayLogic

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

### game.IGameplayLogic.addOneshotObserver

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "game.IGameplayLogic"
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### game.IGameplayLogic.addStateEnterBlocker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "game.IGameplayLogic"
}

### game.IGameplayLogic.addStateExitBlocker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateID, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "game.IGameplayLogic"
}

### game.IGameplayLogic.addStateObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, observer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "game.IGameplayLogic"
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### game.IGameplayLogic.goToLoginByDisconnectRQ

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "game.IGameplayLogic"
}

### game.IGameplayLogic.goToLoginByError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "game.IGameplayLogic"
}

### game.IGameplayLogic.goToLoginByEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "game.IGameplayLogic"
}

**Additional Topics:** Events and Handlers

### game.IGameplayLogic.goToLoginByKick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "game.IGameplayLogic"
}

### game.IGameplayLogic.goToLoginByRQ

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "game.IGameplayLogic"
}

### game.IGameplayLogic.postStateEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "game.IGameplayLogic"
}

**Additional Topics:** Events and Handlers

### game.IGameplayLogic.quitFromGame

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "game.IGameplayLogic"
}

### game.IGameplayLogic.removeStateObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, observer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "game.IGameplayLogic"
}

**Additional Topics:** Client-Server Communication, Events and Handlers

### game.IGameplayLogic.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "game.IGameplayLogic"
}

### game.IGameplayLogic.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "game.IGameplayLogic"
}

### game.IGameplayLogic.tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "game.IGameplayLogic"
}

**Additional Topics:** Timers and Scheduling

### game.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### game.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics

### game.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### game.LOG_NOTE

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### game.ServiceLocator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "connectionMgr", 
    "gameplay"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### game.abort

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### game.addChatMsg

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*msg)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### game.autoFlushPythonLog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### game.checkBotNet

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### game.convertKeyEvent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (event)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Controls and Input

### game.convertMouseEvent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (event)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Controls and Input

### game.expandMacros

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (line)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### game.fini

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### game.g_critMemHandler

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers

### game.g_replayCtrl

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 39, 
  "attribute_names": [
    {
      "name": "_BattleReplay__replayCtrl", 
      "type": "BigWorld.WGReplayController"
    }, 
    {
      "name": "_BattleReplay__cameraMatrixBeforeRewind", 
      "type": "Math.Matrix"
    }, 
    {
      "name": "_BattleReplay__playbackSpeedModifiersStr", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "_BattleReplay__updateGunOnTimeWarp", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_BattleReplay__warpTime", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "onCommandReceived", 
      "type": "Event.Event"
    }, 
    {
      "name": "_BattleReplay__playerDatabaseID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_BattleReplay__wasKillCamActived", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_BattleReplay__playbackSpeedModifiers", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "_BattleReplay__fileName", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_BattleReplay__playList", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_BattleReplay__lastObservedVehicleID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_BattleReplay__isAutoRecordingEnabled", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_BattleReplay__equipmentId", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_BattleReplay__isFinished", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onAmmoSettingChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "onStopped", 
      "type": "Event.Event"
    }, 
    {
      "name": "_BattleReplay__previousPeriod", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "replayTimeout", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_BattleReplay__playbackSpeedIdx", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_BattleReplay__aoi", 
      "type": "BattleReplay.SimulatedAoI"
    }, 
    {
      "name": "_BattleReplay__isChatPlaybackEnabled", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_BattleReplay__quitAfterStop", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_BattleReplay__gunWasLockedBeforePause", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_BattleReplay__enableTimeWarp", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_BattleReplay__isFinishAfterKillCamEnds", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onServerAimChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_BattleReplay__arenaPeriod", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_BattleReplay__arenaStartTime", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_BattleReplay__savedPlaybackSpeedIdx", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_BattleReplay__replayDir", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_BattleReplay__serverSettings", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_BattleReplay__rewind", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_BattleReplay__isMenuShowed", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_BattleReplay__isPlayingPlayList", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_BattleReplay__ctrlModeBeforeRewind", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_BattleReplay__originalPickleLoads", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_BattleReplay__settings", 
      "type": "ResMgr.DataSection"
    }, 
    {
      "name": "_BattleReplay__isVehicleChanging", 
      "type": "__builtin__.bool"
    }
  ], 
  "class": "BattleReplay.BattleReplay"
}

**Additional Topics:** Replays and Battle Recording

### game.g_systemEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    {
      "name": "onDependencyConfigReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onFestivityConfigReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDependenciesReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBeforeSend", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "system_events.SystemEvents"
}

**Additional Topics:** Events and Handlers, Platform and System Integration

### game.getAuthRealm

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Security and Validation

### game.handleAxisEvent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (event)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers

### game.handleInputLangChangeEvent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Controls and Input

### game.handleKeyEvent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (event)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Controls and Input

### game.handleMouseEvent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (event)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Controls and Input

### game.init

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (scriptConfig, engineConfig, userPreferences)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### game.onBeforeSend

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### game.onCameraChange

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (oldCamera)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Camera and View

### game.onChangeEnvironments

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (inside)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Maps and Environment

### game.onConnected

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### game.onDisconnected

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### game.onFini

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### game.onGeometryMapped

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (spaceID, path)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### game.onLoginToCellFailed

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### game.onMemoryCritical

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Damage and Destruction

### game.onRecreateDevice

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### game.onRepeatKeyEvent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (event)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Controls and Input

### game.onStreamComplete

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (streamID, desc, data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### game.requestQuit

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### game.start

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### game.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication

### game.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### game.wg_onChunkLoad

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (spaceID, chunkID, numDestructibles, isOutside)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### game.wg_onChunkLoose

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (spaceID, chunkID, isOutside)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### game.wg_playModuleDestructionAnimation

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (chunkID, destrIndex, moduleIndex, isShotDamage, isHavokSpawnedDestructibles)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Animation, Damage and Destruction

## Relationships

- game - **EXPOSES_RUNTIME_INSTANCE** -> BattleReplay.BattleReplay (Instance found in module global namespace)
- game - **IMPORTS** -> AreaDestructibles (Runtime module namespace reference)
- game - **IMPORTS** -> locale (Runtime module namespace reference)
- game - **IMPORTS** -> functools (Runtime module namespace reference)
- game - **IMPORTS** -> WebBrowser (Runtime module namespace reference)
- game - **IMPORTS** -> Input (Runtime module namespace reference)
- game - **IMPORTS** -> VOIP (Runtime module namespace reference)
- game - **IMPORTS** -> gui.impl.dialogs.dialogs (Runtime module namespace reference)
- game - **IMPORTS** -> helpers.log (Runtime module namespace reference)
- game - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- game - **IMPORTS** -> messenger.MessengerEntry (Runtime module namespace reference)
- game - **IMPORTS** -> constants (Runtime module namespace reference)
- game - **IMPORTS** -> services_config (Runtime module namespace reference)
- game - **IMPORTS** -> helpers.OfflineMode (Runtime module namespace reference)
- game - **IMPORTS** -> GUI (Runtime module namespace reference)
- game - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- game - **IMPORTS** -> Account (Runtime module namespace reference)
- game - **IMPORTS** -> gui.InputHandler (Runtime module namespace reference)
- game - **IMPORTS** -> helpers.LightingGenerationMode (Runtime module namespace reference)
- game - **IMPORTS** -> Settings (Runtime module namespace reference)
- game - **IMPORTS** -> typing (Runtime module namespace reference)
- game - **IMPORTS** -> MusicControllerWWISE (Runtime module namespace reference)
- game - **IMPORTS** -> sys (Runtime module namespace reference)
- game - **IMPORTS** -> helpers.RSSDownloader (Runtime module namespace reference)
- game.IConnectionManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- game.IConnectionManager - **DECLARES_METHOD** -> game.IConnectionManager.initiateConnection (Runtime class dictionary)
- game.IConnectionManager - **DECLARES_METHOD** -> game.IConnectionManager.isConnected (Runtime class dictionary)
- game.IConnectionManager - **DECLARES_PROPERTY** -> game.IConnectionManager.serverUserName (Runtime property descriptor)
- game.IConnectionManager - **DECLARES_METHOD** -> game.IConnectionManager.setLastLogin (Runtime class dictionary)
- game.IConnectionManager - **DECLARES_PROPERTY** -> game.IConnectionManager.connectionMethod (Runtime property descriptor)
- game.IConnectionManager - **DECLARES_METHOD** -> game.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- game.IConnectionManager - **DECLARES_PROPERTY** -> game.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- game.IConnectionManager - **DECLARES_PROPERTY** -> game.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- game.IConnectionManager - **DECLARES_METHOD** -> game.IConnectionManager.isDisconnected (Runtime class dictionary)
- game.IConnectionManager - **DECLARES_PROPERTY** -> game.IConnectionManager.areaID (Runtime property descriptor)
- game.IConnectionManager - **DECLARES_PROPERTY** -> game.IConnectionManager.loginName (Runtime property descriptor)
- game.IConnectionManager - **DECLARES_METHOD** -> game.IConnectionManager.disconnect (Runtime class dictionary)
- game.IConnectionManager - **DECLARES_METHOD** -> game.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- game.IConnectionManager - **DECLARES_PROPERTY** -> game.IConnectionManager.url (Runtime property descriptor)
- game.IConnectionManager - **DECLARES_METHOD** -> game.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- game.IConnectionManager - **DECLARES_PROPERTY** -> game.IConnectionManager.lastLoginName (Runtime property descriptor)
- game.IConnectionManager - **DECLARES_PROPERTY** -> game.IConnectionManager.availableHosts (Runtime property descriptor)
- game.IConnectionManager - **DECLARES_METHOD** -> game.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- game.IConnectionManager - **DECLARES_PROPERTY** -> game.IConnectionManager.databaseID (Runtime property descriptor)
- game.IConnectionManager - **DECLARES_METHOD** -> game.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- game.IConnectionManager - **DECLARES_PROPERTY** -> game.IConnectionManager.peripheryID (Runtime property descriptor)
- game.IConnectionManager - **DECLARES_METHOD** -> game.IConnectionManager.isStandalone (Runtime class dictionary)
- game - **IMPORTS** -> CommandMapping (Runtime module namespace reference)
- game.IGameplayLogic - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- game.IGameplayLogic - **DECLARES_METHOD** -> game.IGameplayLogic.goToLoginByRQ (Runtime class dictionary)
- game.IGameplayLogic - **DECLARES_METHOD** -> game.IGameplayLogic.addOneshotObserver (Runtime class dictionary)
- game.IGameplayLogic - **DECLARES_METHOD** -> game.IGameplayLogic.quitFromGame (Runtime class dictionary)
- game.IGameplayLogic - **DECLARES_METHOD** -> game.IGameplayLogic.stop (Runtime class dictionary)
- game.IGameplayLogic - **DECLARES_METHOD** -> game.IGameplayLogic.goToLoginByEvent (Runtime class dictionary)
- game.IGameplayLogic - **DECLARES_METHOD** -> game.IGameplayLogic.goToLoginByKick (Runtime class dictionary)
- game.IGameplayLogic - **DECLARES_METHOD** -> game.IGameplayLogic.goToLoginByError (Runtime class dictionary)
- game.IGameplayLogic - **DECLARES_METHOD** -> game.IGameplayLogic.addStateExitBlocker (Runtime class dictionary)
- game.IGameplayLogic - **DECLARES_METHOD** -> game.IGameplayLogic.tick (Runtime class dictionary)
- game.IGameplayLogic - **DECLARES_METHOD** -> game.IGameplayLogic.postStateEvent (Runtime class dictionary)
- game.IGameplayLogic - **DECLARES_METHOD** -> game.IGameplayLogic.removeStateObserver (Runtime class dictionary)
- game.IGameplayLogic - **DECLARES_METHOD** -> game.IGameplayLogic.addStateEnterBlocker (Runtime class dictionary)
- game.IGameplayLogic - **DECLARES_METHOD** -> game.IGameplayLogic.start (Runtime class dictionary)
- game.IGameplayLogic - **DECLARES_METHOD** -> game.IGameplayLogic.goToLoginByDisconnectRQ (Runtime class dictionary)
- game.IGameplayLogic - **DECLARES_METHOD** -> game.IGameplayLogic.addStateObserver (Runtime class dictionary)
- game.ServiceLocator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- game - **IMPORTS** -> gui.shared.personality (Runtime module namespace reference)
- game - **IMPORTS** -> future.moves.pickle (Runtime module namespace reference)
- game - **IMPORTS** -> zlib (Runtime module namespace reference)
- game - **EXPOSES_RUNTIME_INSTANCE** -> system_events.SystemEvents (Instance found in module global namespace)
- game - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- game - **IMPORTS** -> TriggersManager (Runtime module namespace reference)
- game - **IMPORTS** -> gui.game_loading.loading (Runtime module namespace reference)
- game - **IMPORTS** -> persistent_data_cache (Runtime module namespace reference)