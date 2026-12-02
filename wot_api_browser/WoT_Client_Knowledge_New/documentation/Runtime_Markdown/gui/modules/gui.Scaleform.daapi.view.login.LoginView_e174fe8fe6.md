# gui.Scaleform.daapi.view.login.LoginView

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.login.LoginView
- **Objects:** 284
- **Updated:** 2026-12-02 11:02:39

## Objects

### gui.Scaleform.daapi.view.login.LoginView

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/login/LoginView.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 60, 
  "attribute_names": [
    "AUTO_LOGIN_QUERY_ENABLED", 
    "AUTO_LOGIN_QUERY_URL", 
    "ArgsEvent", 
    "BigWorld", 
    "CONST_CONTAINER", 
    "CustomLoginStatuses", 
    "DialogPredicate", 
    "DialogsInterface", 
    "EVENT_BUS_SCOPE", 
    "GUI_SETTINGS", 
    "HANGAR_LOADING_STATE", 
    "IBattleSessionProvider", 
    "IConnectionManager", 
    "IGuiLoader", 
    "ILoginManager", 
    "INVALID_FIELDS", 
    "IStatisticsCollector", 
    "LOGIN_STATUS", 
    "LoadViewEvent", 
    "LoginEvent", 
    "LoginEventEx", 
    "LoginPageMeta", 
    "LoginView", 
    "OpenLinkEvent", 
    "R", 
    "ResSimpleDialogBuilder", 
    "SFViewLoadParams", 
    "ServersDataProvider", 
    "VIEW_ALIAS", 
    "View", 
    "Waiting", 
    "WindowFlags", 
    "WindowStatus", 
    "_STATUS_TO_INVALID_FIELDS_MAPPING", 
    "_ms", 
    "absolute_import", 
    "adisp_process", 
    "backport", 
    "createLoginMode", 
    "defaultdict", 
    "dependency", 
    "dialogs", 
    "events", 
    "g_eventBus", 
    "g_playerEvents", 
    "g_preDefinedHosts", 
    "getFullClientVersion", 
    "json", 
    "makeHtmlString", 
    "makeLocalServerTime", 
    "showSimple", 
    "uniprof", 
    "wg_async", 
    "wg_await"
  ]
}

### gui.Scaleform.daapi.view.login.LoginView.AUTO_LOGIN_QUERY_ENABLED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### gui.Scaleform.daapi.view.login.LoginView.AUTO_LOGIN_QUERY_URL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

auto.login.app:0000

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.login.LoginView.ArgsEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "UPDATE_ARGS"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.Scaleform.daapi.view.login.LoginView.CONST_CONTAINER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.login.LoginView.CONST_CONTAINER.ALL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.CONST_CONTAINER"
}

### gui.Scaleform.daapi.view.login.LoginView.CONST_CONTAINER._CONST_CONTAINER__doInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.CONST_CONTAINER"
}

### gui.Scaleform.daapi.view.login.LoginView.CONST_CONTAINER.getIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.CONST_CONTAINER"
}

### gui.Scaleform.daapi.view.login.LoginView.CONST_CONTAINER.getKeyByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.CONST_CONTAINER"
}

### gui.Scaleform.daapi.view.login.LoginView.CONST_CONTAINER.hasKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.CONST_CONTAINER"
}

### gui.Scaleform.daapi.view.login.LoginView.CONST_CONTAINER.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.CONST_CONTAINER"
}

### gui.Scaleform.daapi.view.login.LoginView.CustomLoginStatuses

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ACCESS_FORBIDDEN_TO_PERIPHERY", 
    "ANOTHER_PERIPHERY", 
    "CENTER_RESTART", 
    "CHECKOUT_ERROR", 
    "VERSION_MISMATCH"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.login.LoginView.DialogPredicate

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (window)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.login.LoginView.EVENT_BUS_SCOPE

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

### gui.Scaleform.daapi.view.login.LoginView.GUI_SETTINGS

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

### gui.Scaleform.daapi.view.login.LoginView.HANGAR_LOADING_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "CONNECTED", 
    "COUNT", 
    "DISCONNECTED", 
    "FINISH_LOADING_SPACE", 
    "FINISH_LOADING_TUTORIAL", 
    "FINISH_LOADING_VEHICLE", 
    "HANGAR_READY", 
    "HANGAR_UI_READY", 
    "LOGIN", 
    "QUESTS_SYNC", 
    "SHOW_GUI", 
    "START_LOADING_SPACE", 
    "START_LOADING_TUTORIAL", 
    "START_LOADING_VEHICLE", 
    "TRAINING_UI_READY", 
    "USER_SERVER_SETTINGS_SYNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider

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

### gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.login.LoginView.IConnectionManager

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

### gui.Scaleform.daapi.view.login.LoginView.IConnectionManager.areaID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.IConnectionManager"
}

### gui.Scaleform.daapi.view.login.LoginView.IConnectionManager.availableHosts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.IConnectionManager"
}

### gui.Scaleform.daapi.view.login.LoginView.IConnectionManager.checkClientServerVersions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientVersion, serverVersion)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.IConnectionManager"
}

**Additional Topics:** Client-Server Communication

### gui.Scaleform.daapi.view.login.LoginView.IConnectionManager.connectionMethod

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.IConnectionManager"
}

### gui.Scaleform.daapi.view.login.LoginView.IConnectionManager.databaseID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.IConnectionManager"
}

### gui.Scaleform.daapi.view.login.LoginView.IConnectionManager.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.IConnectionManager"
}

### gui.Scaleform.daapi.view.login.LoginView.IConnectionManager.initiateConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, password, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.IConnectionManager"
}

### gui.Scaleform.daapi.view.login.LoginView.IConnectionManager.isAvailablePeriphery

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.IConnectionManager"
}

### gui.Scaleform.daapi.view.login.LoginView.IConnectionManager.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.IConnectionManager"
}

### gui.Scaleform.daapi.view.login.LoginView.IConnectionManager.isDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.IConnectionManager"
}

### gui.Scaleform.daapi.view.login.LoginView.IConnectionManager.isStandalone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.IConnectionManager"
}

### gui.Scaleform.daapi.view.login.LoginView.IConnectionManager.lastLoginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.IConnectionManager"
}

### gui.Scaleform.daapi.view.login.LoginView.IConnectionManager.loginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.IConnectionManager"
}

### gui.Scaleform.daapi.view.login.LoginView.IConnectionManager.peripheryID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.IConnectionManager"
}

### gui.Scaleform.daapi.view.login.LoginView.IConnectionManager.peripheryRoutingGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.IConnectionManager"
}

### gui.Scaleform.daapi.view.login.LoginView.IConnectionManager.serverUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.IConnectionManager"
}

### gui.Scaleform.daapi.view.login.LoginView.IConnectionManager.serverUserNameShort

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.IConnectionManager"
}

### gui.Scaleform.daapi.view.login.LoginView.IConnectionManager.setKickedFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.IConnectionManager"
}

### gui.Scaleform.daapi.view.login.LoginView.IConnectionManager.setLastLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, email)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.IConnectionManager"
}

### gui.Scaleform.daapi.view.login.LoginView.IConnectionManager.setPeripheryRoutingGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routingGroup, availableHosts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.IConnectionManager"
}

### gui.Scaleform.daapi.view.login.LoginView.IConnectionManager.stopRetryConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.IConnectionManager"
}

### gui.Scaleform.daapi.view.login.LoginView.IConnectionManager.url

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.IConnectionManager"
}

### gui.Scaleform.daapi.view.login.LoginView.IGuiLoader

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

### gui.Scaleform.daapi.view.login.LoginView.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.IGuiLoader"
}

### gui.Scaleform.daapi.view.login.LoginView.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.IGuiLoader"
}

### gui.Scaleform.daapi.view.login.LoginView.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.IGuiLoader"
}

### gui.Scaleform.daapi.view.login.LoginView.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.IGuiLoader"
}

### gui.Scaleform.daapi.view.login.LoginView.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.IGuiLoader"
}

### gui.Scaleform.daapi.view.login.LoginView.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.IGuiLoader"
}

### gui.Scaleform.daapi.view.login.LoginView.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.IGuiLoader"
}

### gui.Scaleform.daapi.view.login.LoginView.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.IGuiLoader"
}

### gui.Scaleform.daapi.view.login.LoginView.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.IGuiLoader"
}

### gui.Scaleform.daapi.view.login.LoginView.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.IGuiLoader"
}

### gui.Scaleform.daapi.view.login.LoginView.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.IGuiLoader"
}

### gui.Scaleform.daapi.view.login.LoginView.ILoginManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "addOnWgcErrorListener", 
    "checkWgcCouldRetry", 
    "clearPreferences", 
    "clearToken2Preference", 
    "fini", 
    "getAvailableSocialNetworks", 
    "getPreference", 
    "getWgcPublication", 
    "init", 
    "initiateLogin", 
    "initiateRelogin", 
    "initiateSocialLogin", 
    "isWgcSteam", 
    "onConnectionInitiated", 
    "onConnectionRejected", 
    "removeOnWgcErrorListener", 
    "servers", 
    "stopWgc", 
    "tryPrepareWGCLogin", 
    "tryWgcLogin", 
    "wgcAvailable", 
    "writePeripheryLifetime", 
    "writePreferences"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.login.LoginView.ILoginManager.addOnWgcErrorListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.ILoginManager"
}

### gui.Scaleform.daapi.view.login.LoginView.ILoginManager.checkWgcCouldRetry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, loginStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.ILoginManager"
}

### gui.Scaleform.daapi.view.login.LoginView.ILoginManager.clearPreferences

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.ILoginManager"
}

### gui.Scaleform.daapi.view.login.LoginView.ILoginManager.clearToken2Preference

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.ILoginManager"
}

### gui.Scaleform.daapi.view.login.LoginView.ILoginManager.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.ILoginManager"
}

### gui.Scaleform.daapi.view.login.LoginView.ILoginManager.getAvailableSocialNetworks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.ILoginManager"
}

### gui.Scaleform.daapi.view.login.LoginView.ILoginManager.getPreference

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.ILoginManager"
}

### gui.Scaleform.daapi.view.login.LoginView.ILoginManager.getWgcPublication

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.ILoginManager"
}

### gui.Scaleform.daapi.view.login.LoginView.ILoginManager.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.ILoginManager"
}

### gui.Scaleform.daapi.view.login.LoginView.ILoginManager.initiateLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, email, password, serverName, isSocialToken2Login, rememberUser)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.ILoginManager"
}

### gui.Scaleform.daapi.view.login.LoginView.ILoginManager.initiateRelogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token2, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.ILoginManager"
}

### gui.Scaleform.daapi.view.login.LoginView.ILoginManager.initiateSocialLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, socialNetworkName, serverName, rememberUser, isRegistration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.ILoginManager"
}

### gui.Scaleform.daapi.view.login.LoginView.ILoginManager.isWgcSteam

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.ILoginManager"
}

### gui.Scaleform.daapi.view.login.LoginView.ILoginManager.removeOnWgcErrorListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.ILoginManager"
}

### gui.Scaleform.daapi.view.login.LoginView.ILoginManager.servers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.ILoginManager"
}

### gui.Scaleform.daapi.view.login.LoginView.ILoginManager.stopWgc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.ILoginManager"
}

### gui.Scaleform.daapi.view.login.LoginView.ILoginManager.tryPrepareWGCLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.ILoginManager"
}

### gui.Scaleform.daapi.view.login.LoginView.ILoginManager.tryWgcLogin

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.ILoginManager"
}

### gui.Scaleform.daapi.view.login.LoginView.ILoginManager.wgcAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.ILoginManager"
}

### gui.Scaleform.daapi.view.login.LoginView.ILoginManager.writePeripheryLifetime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.ILoginManager"
}

### gui.Scaleform.daapi.view.login.LoginView.ILoginManager.writePreferences

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.ILoginManager"
}

### gui.Scaleform.daapi.view.login.LoginView.INVALID_FIELDS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ALL_VALID", 
    "LOGIN_INVALID", 
    "LOGIN_PWD_INVALID", 
    "PWD_INVALID", 
    "SERVER_INVALID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.login.LoginView.IStatisticsCollector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "fini", 
    "getSessionData", 
    "getStatistics", 
    "init", 
    "needCollectSessionData", 
    "needCollectSystemData", 
    "noteHangarLoadingState", 
    "noteLastArenaData", 
    "reset", 
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.login.LoginView.IStatisticsCollector.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.login.LoginView.IStatisticsCollector.getSessionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.login.LoginView.IStatisticsCollector.getStatistics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.login.LoginView.IStatisticsCollector.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.login.LoginView.IStatisticsCollector.needCollectSessionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.login.LoginView.IStatisticsCollector.needCollectSystemData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.login.LoginView.IStatisticsCollector.noteHangarLoadingState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.login.LoginView.IStatisticsCollector.noteLastArenaData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaTypeID, arenaUniqueID, arenaTeam, randomEvents, blArenaPeriod)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.login.LoginView.IStatisticsCollector.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.login.LoginView.IStatisticsCollector.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.login.LoginView.IStatisticsCollector.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.login.LoginView.IStatisticsCollector.update

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.IStatisticsCollector"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.login.LoginView.LOGIN_STATUS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "ALREADY_ONLINE_LOCALLY", 
    "CANCELLED", 
    "CONNECTION_FAILED", 
    "DNS_LOOKUP_FAILED", 
    "LOGGED_ON", 
    "LOGGED_ON_OFFLINE", 
    "LOGIN_BAD_PROTOCOL_VERSION", 
    "LOGIN_CUSTOM_DEFINED_ERROR", 
    "LOGIN_REJECTED_ALREADY_LOGGED_IN", 
    "LOGIN_REJECTED_BAD_DIGEST", 
    "LOGIN_REJECTED_BAN", 
    "LOGIN_REJECTED_DB_GENERAL_FAILURE", 
    "LOGIN_REJECTED_DB_NOT_READY", 
    "LOGIN_REJECTED_ILLEGAL_CHARACTERS", 
    "LOGIN_REJECTED_INVALID_PASSWORD", 
    "LOGIN_REJECTED_NO_SUCH_USER", 
    "LOGIN_REJECTED_RATE_LIMITED", 
    "LOGIN_REJECTED_SERVER_NOT_READY", 
    "NOT_SET", 
    "SESSION_END", 
    "UNKNOWN_ERROR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.login.LoginView.LoadViewEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.events._ViewEvent"
  ]
}

### gui.Scaleform.daapi.view.login.LoginView.LoginEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "CANCEL_LGN_QUEUE", 
    "CONNECTION_FAILED", 
    "DISCONNECTION_STARTED", 
    "LOGIN_VIEW_READY"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### gui.Scaleform.daapi.view.login.LoginView.LoginEventEx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "ON_LOGIN_QUEUE_CLOSED", 
    "SWITCH_LOGIN_QUEUE_TO_AUTO"
  ], 
  "bases": [
    "gui.shared.events.LoginEvent"
  ]
}

### gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "as_doAutoLoginS", 
    "as_enableS", 
    "as_getServersDPS", 
    "as_resetPasswordS", 
    "as_setCapsLockStateS", 
    "as_setCopyrightS", 
    "as_setDefaultValuesS", 
    "as_setErrorMessageS", 
    "as_setKeyboardLangS", 
    "as_setLoginWarningHideS", 
    "as_setLoginWarningS", 
    "as_setSelectedServerIndexS", 
    "as_setVersionS", 
    "as_showFilledLoginFormS", 
    "as_showHealthNoticeS", 
    "as_showSimpleFormS", 
    "as_showSteamLoginFormS", 
    "as_switchToAutoAndSubmitS", 
    "changeAccount", 
    "isCSISUpdateOnRequest", 
    "isToken", 
    "onEscape", 
    "onLogin", 
    "onLoginBySocial", 
    "onLoginNameUpdated", 
    "onRecovery", 
    "onRegister", 
    "onSetRememberPassword", 
    "onTextLinkClick", 
    "resetToken", 
    "showLegal", 
    "startListenCsisUpdate"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.View.View"
  ]
}

### gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta.as_doAutoLoginS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta"
}

### gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta.as_enableS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta"
}

### gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta.as_getServersDPS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta"
}

### gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta.as_resetPasswordS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta"
}

### gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta.as_setCapsLockStateS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta"
}

### gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta.as_setCopyrightS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, copyrightVal, legalInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta"
}

### gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta.as_setDefaultValuesS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta"
}

### gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta.as_setErrorMessageS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg, errorCode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta"
}

### gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta.as_setKeyboardLangS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta"
}

### gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta.as_setLoginWarningHideS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta"
}

### gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta.as_setLoginWarningS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta"
}

### gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta.as_setSelectedServerIndexS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta"
}

### gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta.as_setVersionS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, version)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta"
}

### gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta.as_showFilledLoginFormS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta"
}

### gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta.as_showHealthNoticeS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, text)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta"
}

### gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta.as_showSimpleFormS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isShow, socialList, showRegisterLink)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta"
}

### gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta.as_showSteamLoginFormS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta"
}

### gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta.as_switchToAutoAndSubmitS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta"
}

### gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta.changeAccount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta"
}

### gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta.isCSISUpdateOnRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta"
}

### gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta.isToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta"
}

### gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta.onEscape

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta"
}

### gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta.onLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user, password, host, isSocial)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta"
}

### gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta.onLoginBySocial

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, socialId, host)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta"
}

### gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta.onLoginNameUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta"
}

### gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta.onRecovery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta"
}

### gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta.onRegister

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, host)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta"
}

### gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta.onSetRememberPassword

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, remember)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta"
}

### gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta.onTextLinkClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, linkId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta"
}

### gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta.resetToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta"
}

### gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta.showLegal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta"
}

### gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta.startListenCsisUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, startListenCsis)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta"
}

### gui.Scaleform.daapi.view.login.LoginView.LoginView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 45, 
  "attribute_names": [
    "_LoginView__checkUserInputState", 
    "_LoginView__clearFields", 
    "_LoginView__clearPeripheryRouting", 
    "_LoginView__closeLoginQueueDialog", 
    "_LoginView__closeLoginRetryDialog", 
    "_LoginView__closeOpenedDialogs", 
    "_LoginView__getServerText", 
    "_LoginView__gui", 
    "_LoginView__loginRejectedBan", 
    "_LoginView__loginRejectedRateLimited", 
    "_LoginView__loginRejectedUpdateNeeded", 
    "_LoginView__loginRejectedWithCustomState", 
    "_LoginView__showExitDialog", 
    "_LoginView__showLoginRetryDialog", 
    "_LoginView__updateServersList", 
    "_clearLoginView", 
    "_dispose", 
    "_dropLoginQueue", 
    "_onHandleQueue", 
    "_onKickedWhileLogin", 
    "_onLoggedOn", 
    "_onLoginQueueClosed", 
    "_onLoginQueueSwitched", 
    "_onLoginRejected", 
    "_populate", 
    "changeAccount", 
    "connectionMgr", 
    "isToken", 
    "loginManager", 
    "onEscape", 
    "onLogin", 
    "onLoginNameUpdated", 
    "onRecovery", 
    "onRegister", 
    "onSetRememberPassword", 
    "onTextLinkClick", 
    "resetToken", 
    "sessionProvider", 
    "showLegal", 
    "startListenCsisUpdate", 
    "statsCollector", 
    "update"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.LoginPageMeta.LoginPageMeta"
  ]
}

### gui.Scaleform.daapi.view.login.LoginView.LoginView._LoginView__checkUserInputState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.LoginView"
}

### gui.Scaleform.daapi.view.login.LoginView.LoginView._LoginView__clearFields

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invalidField)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.LoginView"
}

### gui.Scaleform.daapi.view.login.LoginView.LoginView._LoginView__clearPeripheryRouting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.LoginView"
}

### gui.Scaleform.daapi.view.login.LoginView.LoginView._LoginView__closeLoginQueueDialog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.LoginView"
}

### gui.Scaleform.daapi.view.login.LoginView.LoginView._LoginView__closeLoginRetryDialog

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.LoginView"
}

### gui.Scaleform.daapi.view.login.LoginView.LoginView._LoginView__closeOpenedDialogs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.LoginView"
}

### gui.Scaleform.daapi.view.login.LoginView.LoginView._LoginView__getServerText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.LoginView"
}

### gui.Scaleform.daapi.view.login.LoginView.LoginView._LoginView__loginRejectedBan

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, responseData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.LoginView"
}

### gui.Scaleform.daapi.view.login.LoginView.LoginView._LoginView__loginRejectedRateLimited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.LoginView"
}

### gui.Scaleform.daapi.view.login.LoginView.LoginView._LoginView__loginRejectedUpdateNeeded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.LoginView"
}

### gui.Scaleform.daapi.view.login.LoginView.LoginView._LoginView__loginRejectedWithCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.LoginView"
}

### gui.Scaleform.daapi.view.login.LoginView.LoginView._LoginView__showExitDialog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.LoginView"
}

### gui.Scaleform.daapi.view.login.LoginView.LoginView._LoginView__showLoginRetryDialog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.LoginView"
}

### gui.Scaleform.daapi.view.login.LoginView.LoginView._LoginView__updateServersList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.LoginView"
}

### gui.Scaleform.daapi.view.login.LoginView.LoginView._clearLoginView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.LoginView"
}

### gui.Scaleform.daapi.view.login.LoginView.LoginView._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.LoginView"
}

### gui.Scaleform.daapi.view.login.LoginView.LoginView._dropLoginQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, loginStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.LoginView"
}

### gui.Scaleform.daapi.view.login.LoginView.LoginView._onHandleQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.LoginView"
}

### gui.Scaleform.daapi.view.login.LoginView.LoginView._onKickedWhileLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.LoginView"
}

### gui.Scaleform.daapi.view.login.LoginView.LoginView._onLoggedOn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.LoginView"
}

### gui.Scaleform.daapi.view.login.LoginView.LoginView._onLoginQueueClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.LoginView"
}

### gui.Scaleform.daapi.view.login.LoginView.LoginView._onLoginQueueSwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.LoginView"
}

### gui.Scaleform.daapi.view.login.LoginView.LoginView._onLoginRejected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, loginStatus, responseData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.LoginView"
}

### gui.Scaleform.daapi.view.login.LoginView.LoginView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.LoginView"
}

### gui.Scaleform.daapi.view.login.LoginView.LoginView.changeAccount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.LoginView"
}

### gui.Scaleform.daapi.view.login.LoginView.LoginView.isToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.LoginView"
}

### gui.Scaleform.daapi.view.login.LoginView.LoginView.onEscape

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.LoginView"
}

### gui.Scaleform.daapi.view.login.LoginView.LoginView.onLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.LoginView"
}

### gui.Scaleform.daapi.view.login.LoginView.LoginView.onLoginNameUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.LoginView"
}

### gui.Scaleform.daapi.view.login.LoginView.LoginView.onRecovery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.LoginView"
}

### gui.Scaleform.daapi.view.login.LoginView.LoginView.onRegister

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, host)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.LoginView"
}

### gui.Scaleform.daapi.view.login.LoginView.LoginView.onSetRememberPassword

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, remember)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.LoginView"
}

### gui.Scaleform.daapi.view.login.LoginView.LoginView.onTextLinkClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, linkId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.LoginView"
}

### gui.Scaleform.daapi.view.login.LoginView.LoginView.resetToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.LoginView"
}

### gui.Scaleform.daapi.view.login.LoginView.LoginView.showLegal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.LoginView"
}

### gui.Scaleform.daapi.view.login.LoginView.LoginView.startListenCsisUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, startListenCsis)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.LoginView"
}

### gui.Scaleform.daapi.view.login.LoginView.LoginView.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.LoginView"
}

### gui.Scaleform.daapi.view.login.LoginView.OpenLinkEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "CLAN_CREATE", 
    "CLAN_RULES", 
    "CLAN_SEARCH", 
    "FIRE_EXTINGUISHERHELP_HELP", 
    "FORT_DESC", 
    "FRONTLINE_CHANGES", 
    "GLOBAL_MAP_CAP", 
    "GLOBAL_MAP_PROMO", 
    "GLOBAL_MAP_PROMO_SUMMARY", 
    "GLOBAL_MAP_SUMMARY", 
    "INVIETES_MANAGEMENT", 
    "LOOT_BOXES_LIST", 
    "MEDKIT_HELP", 
    "MIGRATION", 
    "OPEN_BUNDLE_STEPS", 
    "PARSED", 
    "PAYMENT", 
    "PREM_SHOP", 
    "RECOVERY_PASSWORD", 
    "REGISTRATION", 
    "REPAIRKITHELP_HELP", 
    "REPORT_CONTENT", 
    "SECURITY_SETTINGS", 
    "SPECIFIED", 
    "STEAM_SUBSCRIPTION_MANAGEMENT", 
    "SUPPORT", 
    "TOKEN_SHOP", 
    "WOT_PLUS_SHOP", 
    "WOT_PLUS_STEAM_SHOP"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### gui.Scaleform.daapi.view.login.LoginView.R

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

**Additional Topics:** XML and Game Configuration

### gui.Scaleform.daapi.view.login.LoginView.ResSimpleDialogBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "setMessagesAndButtons"
  ], 
  "bases": [
    "gui.impl.dialogs.builders.SimpleDialogBuilder"
  ]
}

### gui.Scaleform.daapi.view.login.LoginView.ResSimpleDialogBuilder.setMessagesAndButtons

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.ResSimpleDialogBuilder"
}

### gui.Scaleform.daapi.view.login.LoginView.SFViewLoadParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "uiImpl", 
    "window"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.loaders.ViewLoadParams"
  ]
}

### gui.Scaleform.daapi.view.login.LoginView.SFViewLoadParams.uiImpl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.SFViewLoadParams"
}

### gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "_ServersDataProvider__PING_MAX_VALUE", 
    "_ServersDataProvider__checkPingForValidStatus", 
    "_ServersDataProvider__clearLists", 
    "_ServersDataProvider__connectionManager", 
    "_ServersDataProvider__getUpdatedPingStatus", 
    "_ServersDataProvider__onSettingsChanged", 
    "_ServersDataProvider__settingsCore", 
    "_makeVO", 
    "buildList", 
    "clear", 
    "collection", 
    "emptyItem", 
    "fini", 
    "getSelectedID", 
    "getSelectedIdx", 
    "getVO", 
    "isColorBlind", 
    "pyGetSelectedIdx", 
    "rebuildList", 
    "refreshRandomItems", 
    "refreshSingleItem", 
    "requestItemAtHandler", 
    "resetSelectedIndex", 
    "setSelectedID"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.DAAPIDataProvider.SortableDAAPIDataProvider"
  ]
}

### gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider._ServersDataProvider__checkPingForValidStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (incomeStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider"
}

### gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider._ServersDataProvider__clearLists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider"
}

### gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider._ServersDataProvider__getUpdatedPingStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pingStatus, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider"
}

### gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider._ServersDataProvider__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider"
}

### gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider._makeVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider"
}

### gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider.buildList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider"
}

### gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider"
}

### gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider.collection

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider"
}

### gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider.emptyItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider"
}

### gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider"
}

### gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider.getSelectedID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider"
}

### gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider.getSelectedIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider"
}

### gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider.getVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider"
}

### gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider.isColorBlind

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider"
}

### gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider.pyGetSelectedIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider"
}

### gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider.rebuildList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider"
}

### gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider.refreshRandomItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, indexes, items)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider"
}

### gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider.refreshSingleItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider"
}

### gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider.requestItemAtHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider"
}

**Additional Topics:** Client-Server Communication

### gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider.resetSelectedIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider"
}

### gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider.setSelectedID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider"
}

### gui.Scaleform.daapi.view.login.LoginView.VIEW_ALIAS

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

### gui.Scaleform.daapi.view.login.LoginView.View

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_View__tutorialLoader", 
    "_destroy", 
    "_populate", 
    "alias", 
    "canBeClosed", 
    "getCurrentScope", 
    "getParentWindow", 
    "getSubContainersSettings", 
    "getUniqueName", 
    "initSoundManager", 
    "isViewModal", 
    "isVisible", 
    "key", 
    "layer", 
    "onFocusIn", 
    "setCurrentScope", 
    "setParentWindow", 
    "setSettings", 
    "setUniqueName", 
    "settings", 
    "setupContextHints", 
    "soundManager", 
    "uiImpl", 
    "uniqueName", 
    "viewScope"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractViewMeta.AbstractViewMeta", 
    "gui.Scaleform.framework.entities.view_interface.ViewInterface"
  ]
}

### gui.Scaleform.daapi.view.login.LoginView.View._destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.View"
}

### gui.Scaleform.daapi.view.login.LoginView.View._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.View"
}

### gui.Scaleform.daapi.view.login.LoginView.View.alias

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.View"
}

### gui.Scaleform.daapi.view.login.LoginView.View.canBeClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.View"
}

### gui.Scaleform.daapi.view.login.LoginView.View.getCurrentScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.View"
}

### gui.Scaleform.daapi.view.login.LoginView.View.getParentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.View"
}

### gui.Scaleform.daapi.view.login.LoginView.View.getSubContainersSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.View"
}

### gui.Scaleform.daapi.view.login.LoginView.View.getUniqueName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.View"
}

### gui.Scaleform.daapi.view.login.LoginView.View.initSoundManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, soundSpace)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.View"
}

**Additional Topics:** Sound and Audio

### gui.Scaleform.daapi.view.login.LoginView.View.isViewModal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.View"
}

### gui.Scaleform.daapi.view.login.LoginView.View.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.View"
}

### gui.Scaleform.daapi.view.login.LoginView.View.key

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.View"
}

### gui.Scaleform.daapi.view.login.LoginView.View.layer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.View"
}

### gui.Scaleform.daapi.view.login.LoginView.View.onFocusIn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.View"
}

### gui.Scaleform.daapi.view.login.LoginView.View.setCurrentScope

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.View"
}

### gui.Scaleform.daapi.view.login.LoginView.View.setParentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, window)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.View"
}

### gui.Scaleform.daapi.view.login.LoginView.View.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.View"
}

### gui.Scaleform.daapi.view.login.LoginView.View.setUniqueName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.View"
}

### gui.Scaleform.daapi.view.login.LoginView.View.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.View"
}

### gui.Scaleform.daapi.view.login.LoginView.View.setupContextHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.View"
}

### gui.Scaleform.daapi.view.login.LoginView.View.soundManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.View"
}

**Additional Topics:** Sound and Audio

### gui.Scaleform.daapi.view.login.LoginView.View.uiImpl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.View"
}

### gui.Scaleform.daapi.view.login.LoginView.View.uniqueName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.View"
}

### gui.Scaleform.daapi.view.login.LoginView.View.viewScope

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.View"
}

### gui.Scaleform.daapi.view.login.LoginView.Waiting

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_Waiting__appLoader", 
    "_Waiting__getWaiting", 
    "cancelCallback", 
    "close", 
    "getSuspendedWaiting", 
    "getWaiting", 
    "getWaitingView", 
    "hide", 
    "isOpened", 
    "isResumeLocked", 
    "isSuspended", 
    "isVisible", 
    "resume", 
    "rollback", 
    "show", 
    "snapshort", 
    "suspend"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.login.LoginView.Waiting._Waiting__getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.Waiting"
}

### gui.Scaleform.daapi.view.login.LoginView.Waiting.cancelCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.Waiting"
}

### gui.Scaleform.daapi.view.login.LoginView.Waiting.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.Waiting"
}

### gui.Scaleform.daapi.view.login.LoginView.Waiting.getSuspendedWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.Waiting"
}

### gui.Scaleform.daapi.view.login.LoginView.Waiting.getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.Waiting"
}

### gui.Scaleform.daapi.view.login.LoginView.Waiting.getWaitingView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, overlapsUI)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.Waiting"
}

### gui.Scaleform.daapi.view.login.LoginView.Waiting.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.Waiting"
}

### gui.Scaleform.daapi.view.login.LoginView.Waiting.isOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.Waiting"
}

### gui.Scaleform.daapi.view.login.LoginView.Waiting.isResumeLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.Waiting"
}

### gui.Scaleform.daapi.view.login.LoginView.Waiting.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.Waiting"
}

### gui.Scaleform.daapi.view.login.LoginView.Waiting.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.Waiting"
}

### gui.Scaleform.daapi.view.login.LoginView.Waiting.resume

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.Waiting"
}

### gui.Scaleform.daapi.view.login.LoginView.Waiting.rollback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.Waiting"
}

### gui.Scaleform.daapi.view.login.LoginView.Waiting.show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.Waiting"
}

### gui.Scaleform.daapi.view.login.LoginView.Waiting.snapshort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.Waiting"
}

### gui.Scaleform.daapi.view.login.LoginView.Waiting.suspend

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.Waiting"
}

### gui.Scaleform.daapi.view.login.LoginView.WindowFlags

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

### gui.Scaleform.daapi.view.login.LoginView.WindowStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "CREATED", 
    "DESTROYED", 
    "DESTROYING", 
    "LOADED", 
    "LOADING", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.login.LoginView._ms

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.login.LoginView.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.login.LoginView.createLoginMode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.login.LoginView.defaultdict

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### gui.Scaleform.daapi.view.login.LoginView.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginView.defaultdict"
}

### gui.Scaleform.daapi.view.login.LoginView.g_playerEvents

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

### gui.Scaleform.daapi.view.login.LoginView.g_preDefinedHosts

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    {
      "name": "onCsisQueryComplete", 
      "type": "Event.Event"
    }, 
    {
      "name": "_hosts", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_PreDefinedHostList__pingRequester", 
      "type": "predefined_hosts._PingRequester"
    }, 
    {
      "name": "_isDataLoaded", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_PreDefinedHostList__csisAction", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_urlMap", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_PreDefinedHostList__autoLoginQueryState", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onCsisQueryStart", 
      "type": "Event.Event"
    }, 
    {
      "name": "_PreDefinedHostList__recommended", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_PreDefinedHostList__csisResponse", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_PreDefinedHostList__csisUrl", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_PreDefinedHostList__csisCallbackID", 
      "type": "__builtin__.long"
    }, 
    {
      "name": "_nameMap", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_PreDefinedHostList__lastRoamingHosts", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_peripheryMap", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "onPingPerformed", 
      "type": "Event.Event"
    }, 
    {
      "name": "_PreDefinedHostList__availablePeripheriesByRoutingGroup", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_PreDefinedHostList__queryCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_PreDefinedHostList__lastCsisUpdateTime", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_isCSISQueryInProgress", 
      "type": "__builtin__.bool"
    }
  ], 
  "class": "predefined_hosts._PreDefinedHostList"
}

### gui.Scaleform.daapi.view.login.LoginView.getFullClientVersion

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.login.LoginView.makeHtmlString

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.login.LoginView.makeLocalServerTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (serverTime)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.login.LoginView.showSimple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.login.LoginView.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.login.LoginView.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.login.LoginView.ILoginManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.LoginView.ILoginManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.ILoginManager.writePreferences (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.ILoginManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.ILoginManager.getWgcPublication (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.ILoginManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.ILoginManager.tryPrepareWGCLogin (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.ILoginManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.ILoginManager.addOnWgcErrorListener (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.ILoginManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.LoginView.ILoginManager.servers (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.LoginView.ILoginManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.ILoginManager.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.ILoginManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.ILoginManager.removeOnWgcErrorListener (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.ILoginManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.LoginView.ILoginManager.isWgcSteam (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.LoginView.ILoginManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.ILoginManager.writePeripheryLifetime (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.ILoginManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.ILoginManager.tryWgcLogin (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.ILoginManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.ILoginManager.clearToken2Preference (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.ILoginManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.LoginView.ILoginManager.wgcAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.LoginView.ILoginManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.ILoginManager.clearPreferences (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.ILoginManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.ILoginManager.initiateRelogin (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.ILoginManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.ILoginManager.initiateSocialLogin (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.ILoginManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.ILoginManager.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.ILoginManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.ILoginManager.getAvailableSocialNetworks (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.ILoginManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.ILoginManager.checkWgcCouldRetry (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.ILoginManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.ILoginManager.stopWgc (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.ILoginManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.ILoginManager.getPreference (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.ILoginManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.ILoginManager.initiateLogin (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.IStatisticsCollector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.LoginView.IStatisticsCollector - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.IStatisticsCollector.needCollectSystemData (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.IStatisticsCollector - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.IStatisticsCollector.reset (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.IStatisticsCollector - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.IStatisticsCollector.getStatistics (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.IStatisticsCollector - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.IStatisticsCollector.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.IStatisticsCollector - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.LoginView.IStatisticsCollector.update (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.LoginView.IStatisticsCollector - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.IStatisticsCollector.getSessionData (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.IStatisticsCollector - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.IStatisticsCollector.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.IStatisticsCollector - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.IStatisticsCollector.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.IStatisticsCollector - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.IStatisticsCollector.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.IStatisticsCollector - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.IStatisticsCollector.noteHangarLoadingState (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.IStatisticsCollector - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.IStatisticsCollector.noteLastArenaData (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.IStatisticsCollector - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.IStatisticsCollector.needCollectSessionData (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider - **INHERITS** -> gui.Scaleform.framework.entities.DAAPIDataProvider.SortableDAAPIDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider.getVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider.setSelectedID (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider._ServersDataProvider__checkPingForValidStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider.collection (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider.getSelectedID (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider._ServersDataProvider__clearLists (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider.resetSelectedIndex (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider.requestItemAtHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider.isColorBlind (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider._makeVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider._ServersDataProvider__onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider.pyGetSelectedIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider._ServersDataProvider__getUpdatedPingStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider.refreshRandomItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider.buildList (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider.getSelectedIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider.emptyItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider.refreshSingleItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.ServersDataProvider.rebuildList (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.OpenLinkEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.LoginView - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.login.LoginView.WindowStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.LoginView - **IMPORTS** -> gui.impl.dialogs.dialogs (Runtime module namespace reference)
- gui.Scaleform.daapi.view.login.LoginView - **IMPORTS** -> helpers.uniprof (Runtime module namespace reference)
- gui.Scaleform.daapi.view.login.LoginView.LoginEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.LoginView.IConnectionManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.LoginView.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.IConnectionManager.initiateConnection (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.IConnectionManager.isConnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.LoginView.IConnectionManager.serverUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.LoginView.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.IConnectionManager.setLastLogin (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.LoginView.IConnectionManager.connectionMethod (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.LoginView.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.LoginView.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.LoginView.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.LoginView.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.LoginView.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.IConnectionManager.isDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.LoginView.IConnectionManager.areaID (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.LoginView.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.LoginView.IConnectionManager.loginName (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.LoginView.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.IConnectionManager.disconnect (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.LoginView.IConnectionManager.url (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.LoginView.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.LoginView.IConnectionManager.lastLoginName (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.LoginView.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.LoginView.IConnectionManager.availableHosts (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.LoginView.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.LoginView.IConnectionManager.databaseID (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.LoginView.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.LoginView.IConnectionManager.peripheryID (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.LoginView.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.IConnectionManager.isStandalone (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView - **IMPORTS** -> json (Runtime module namespace reference)
- gui.Scaleform.daapi.view.login.LoginView.HANGAR_LOADING_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.LoginView - **EXPOSES_RUNTIME_INSTANCE** -> gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.INVALID_FIELDS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.LoginView - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.login.LoginView.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.LoginView.defaultdict - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.defaultdict.copy (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.LoginView - **INHERITS** -> gui.Scaleform.daapi.view.meta.LoginPageMeta.LoginPageMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.LoginView.LoginView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.LoginView._LoginView__loginRejectedUpdateNeeded (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.LoginView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.LoginView.onLoginNameUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.LoginView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.LoginView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.LoginView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.LoginView._onLoginQueueSwitched (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.LoginView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.LoginView._LoginView__loginRejectedRateLimited (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.LoginView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.LoginView._LoginView__clearPeripheryRouting (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.LoginView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.LoginView._onKickedWhileLogin (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.LoginView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.LoginView._LoginView__updateServersList (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.LoginView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.LoginView.changeAccount (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.LoginView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.LoginView.onRegister (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.LoginView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.LoginView._LoginView__closeLoginQueueDialog (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.LoginView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.LoginView._onLoginRejected (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.LoginView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.LoginView._LoginView__getServerText (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.LoginView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.LoginView._LoginView__loginRejectedWithCustomState (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.LoginView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.LoginView.onTextLinkClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.LoginView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.LoginView._onLoggedOn (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.LoginView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.LoginView._LoginView__showLoginRetryDialog (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.LoginView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.LoginView.onRecovery (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.LoginView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.LoginView.resetToken (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.LoginView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.LoginView._clearLoginView (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.LoginView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.LoginView.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.LoginView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.LoginView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.LoginView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.LoginView._dropLoginQueue (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.LoginView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.LoginView.onEscape (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.LoginView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.LoginView.isToken (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.LoginView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.LoginView.showLegal (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.LoginView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.LoginView._onHandleQueue (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.LoginView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.LoginView._LoginView__loginRejectedBan (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.LoginView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.LoginView._LoginView__clearFields (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.LoginView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.LoginView.onSetRememberPassword (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.LoginView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.LoginView._LoginView__closeLoginRetryDialog (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.LoginView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.LoginView._LoginView__showExitDialog (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.LoginView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.LoginView._LoginView__closeOpenedDialogs (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.LoginView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.LoginView.startListenCsisUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.LoginView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.LoginView._LoginView__checkUserInputState (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.LoginView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.LoginView._onLoginQueueClosed (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.LoginView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.LoginView.onLogin (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.ResSimpleDialogBuilder - **INHERITS** -> gui.impl.dialogs.builders.SimpleDialogBuilder (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.LoginView.ResSimpleDialogBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.ResSimpleDialogBuilder.setMessagesAndButtons (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.CustomLoginStatuses - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.LoginView.WindowFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.LoginView.ArgsEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.LoginView.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta - **INHERITS** -> gui.Scaleform.framework.entities.View.View (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta.as_showSimpleFormS (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta.onLoginNameUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta.onLoginBySocial (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta.as_doAutoLoginS (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta.as_showFilledLoginFormS (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta.as_showSteamLoginFormS (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta.changeAccount (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta.onRegister (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta.as_switchToAutoAndSubmitS (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta.as_setCopyrightS (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta.as_setLoginWarningS (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta.onTextLinkClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta.as_getServersDPS (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta.as_setCapsLockStateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta.as_resetPasswordS (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta.onRecovery (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta.as_showHealthNoticeS (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta.resetToken (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta.as_setVersionS (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta.as_setSelectedServerIndexS (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta.isCSISUpdateOnRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta.onEscape (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta.isToken (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta.as_setErrorMessageS (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta.showLegal (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta.as_enableS (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta.onSetRememberPassword (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta.as_setLoginWarningHideS (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta.startListenCsisUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta.as_setDefaultValuesS (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta.onLogin (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.LoginPageMeta.as_setKeyboardLangS (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.View - **INHERITS** -> gui.Scaleform.framework.entities.abstract.AbstractViewMeta.AbstractViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.LoginView.View - **INHERITS** -> gui.Scaleform.framework.entities.view_interface.ViewInterface (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.LoginView.View - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.View.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.View - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.View.getUniqueName (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.View - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.View.getParentWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.View - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.View.isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.View - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.LoginView.View.layer (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.LoginView.View - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.View.setCurrentScope (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.View - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.View.setUniqueName (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.View - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.View._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.View - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.View.setupContextHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.View - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.LoginView.View.key (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.LoginView.View - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.View.initSoundManager (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.View - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.View.canBeClosed (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.View - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.LoginView.View.viewScope (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.LoginView.View - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.View.isViewModal (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.View - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.LoginView.View.settings (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.LoginView.View - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.View.onFocusIn (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.View - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.LoginView.View.uniqueName (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.LoginView.View - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.LoginView.View.alias (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.LoginView.View - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.View.getCurrentScope (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.View - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.LoginView.View.soundManager (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.LoginView.View - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.LoginView.View.uiImpl (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.LoginView.View - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.View._destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.View - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.View.setParentWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.View - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.View.getSubContainersSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView - **EXPOSES_RUNTIME_INSTANCE** -> predefined_hosts._PreDefinedHostList (Instance found in module global namespace)
- gui.Scaleform.daapi.view.login.LoginView.LOGIN_STATUS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.LoginView.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.LoginView.CONST_CONTAINER - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.CONST_CONTAINER - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.CONST_CONTAINER - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.CONST_CONTAINER - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.CONST_CONTAINER - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.CONST_CONTAINER - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView - **IMPORTS** -> gui.DialogsInterface (Runtime module namespace reference)
- gui.Scaleform.daapi.view.login.LoginView.Waiting - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.LoginView.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.Waiting.cancelCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.Waiting.isOpened (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.Waiting.rollback (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.Waiting.show (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.Waiting.isResumeLocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.Waiting.snapshort (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.Waiting.close (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.Waiting.hide (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.Waiting.getSuspendedWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.Waiting.resume (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.Waiting.isSuspended (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.Waiting.isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.Waiting.suspend (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.Waiting.getWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.Waiting.getWaitingView (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.Waiting - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.Waiting._Waiting__getWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.login.LoginView - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.login.LoginView.LoginEventEx - **INHERITS** -> gui.shared.events.LoginEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.LoginView.SFViewLoadParams - **INHERITS** -> gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.LoginView.SFViewLoadParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.LoginView.SFViewLoadParams.uiImpl (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.LoginView - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.Scaleform.daapi.view.login.LoginView.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.LoginView.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.LoginView.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.LoginView.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.LoginView.IGuiLoader.scale (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.LoginView.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.LoginView.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.LoginView.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.LoginView.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.LoginView.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.LoginView.IGuiLoader.formatters (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.LoginView.IGuiLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.IGuiLoader.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.IGuiLoader - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginView.IGuiLoader.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginView.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.LoginView.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.LoginView.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.LoginView.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.LoginView.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.LoginView.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.LoginView.IGuiLoader - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.LoginView.IGuiLoader.tutorial (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.LoginView.LoadViewEvent - **INHERITS** -> gui.shared.events._ViewEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.LoginView.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)