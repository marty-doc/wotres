# gui.Scaleform.daapi.view.lobby.ServerStats

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.ServerStats
- **Objects:** 118
- **Updated:** 2026-12-02 11:01:03

## Objects

### gui.Scaleform.daapi.view.lobby.ServerStats

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/ServerStats.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "BigWorld", 
    "DialogFlags", 
    "EVENT_BUS_SCOPE", 
    "GUI_SETTINGS", 
    "HOST_AVAILABILITY", 
    "IConnectionManager", 
    "ILegacyListener", 
    "IReloginController", 
    "IServerStatsController", 
    "ISettingsCore", 
    "R", 
    "REQUEST_RATE", 
    "ResSimpleDialogBuilder", 
    "ServerStats", 
    "ServerStatsMeta", 
    "ServersDataProvider", 
    "_logger", 
    "absolute_import", 
    "constants", 
    "dependency", 
    "events", 
    "g_preDefinedHosts", 
    "i18n", 
    "logging", 
    "makeTooltip", 
    "showSimple", 
    "wg_async", 
    "wg_await"
  ]
}

### gui.Scaleform.daapi.view.lobby.ServerStats.DialogFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "TOP_FULLSCREEN_WINDOW", 
    "TOP_WINDOW", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.ServerStats.EVENT_BUS_SCOPE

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

### gui.Scaleform.daapi.view.lobby.ServerStats.GUI_SETTINGS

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

### gui.Scaleform.daapi.view.lobby.ServerStats.HOST_AVAILABILITY

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "IGNORED", 
    "NOT_AVAILABLE", 
    "NOT_RECOMMENDED", 
    "RECOMMENDED", 
    "REQUESTED", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager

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

### gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.areaID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.availableHosts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.checkClientServerVersions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientVersion, serverVersion)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager"
}

**Additional Topics:** Client-Server Communication

### gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.connectionMethod

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.databaseID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.initiateConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, password, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.isAvailablePeriphery

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.isDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.isStandalone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.lastLoginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.loginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.peripheryID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.peripheryRoutingGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.serverUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.serverUserNameShort

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.setKickedFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.setLastLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, email)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.setPeripheryRoutingGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routingGroup, availableHosts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.stopRetryConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.url

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ILegacyListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "onPlayerAdded", 
    "onPlayerRemoved", 
    "onPlayerRosterChanged", 
    "onPlayerStateChanged", 
    "onPlayerTeamNumberChanged", 
    "onPropertyUpdated", 
    "onRostersChanged", 
    "onSettingUpdated", 
    "onTeamStatesReceived"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyIntroListener"
  ]
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ILegacyListener.onPlayerAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, playerInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ILegacyListener"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ILegacyListener.onPlayerRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, playerInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ILegacyListener"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ILegacyListener.onPlayerRosterChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, actorInfo, playerInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ILegacyListener"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ILegacyListener.onPlayerStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, roster, accountInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ILegacyListener"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ILegacyListener.onPlayerTeamNumberChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ILegacyListener"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ILegacyListener.onPropertyUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, propertyName, propertyValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ILegacyListener"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ILegacyListener.onRostersChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, rosters, full)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ILegacyListener"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ILegacyListener.onSettingUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, settingName, settingValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ILegacyListener"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ILegacyListener.onTeamStatesReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, team1State, team2State)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ILegacyListener"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.IReloginController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "doRelogin", 
    "isActive"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.ServerStats.IReloginController.doRelogin

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.IReloginController"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.IReloginController.isActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.IReloginController"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.IServerStatsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getFormattedStats", 
    "getStats", 
    "onStatsReceived"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.ServerStats.IServerStatsController.getFormattedStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.IServerStatsController"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.IServerStatsController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.IServerStatsController"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.R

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

### gui.Scaleform.daapi.view.lobby.ServerStats.REQUEST_RATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ALWAYS", 
    "NEVER", 
    "ON_REQUEST"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication

### gui.Scaleform.daapi.view.lobby.ServerStats.ResSimpleDialogBuilder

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

### gui.Scaleform.daapi.view.lobby.ServerStats.ResSimpleDialogBuilder.setMessagesAndButtons

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ResSimpleDialogBuilder"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_ServerStats__onRelogin", 
    "_ServerStats__onServersUpdate", 
    "_ServerStats__onStatsReceived", 
    "_dispose", 
    "_populate", 
    "_settingsCore", 
    "_updateCurrentServerInfo", 
    "_updateRoamingCtrl", 
    "_updateServersList", 
    "connectionMgr", 
    "relogin", 
    "reloginCtrl", 
    "serverStats", 
    "startListenCsisUpdate"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.ServerStatsMeta.ServerStatsMeta", 
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener"
  ]
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats._ServerStats__onRelogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isCompleted)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats._ServerStats__onServersUpdate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats._ServerStats__onStatsReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats._updateCurrentServerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats._updateRoamingCtrl

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats._updateServersList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats.relogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats.startListenCsisUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, startListenCsis)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServerStatsMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "as_changePeripheryFailedS", 
    "as_disableRoamingDDS", 
    "as_getServersDPS", 
    "as_setSelectedServerIndexS", 
    "as_setServerStatsInfoS", 
    "as_setServerStatsS", 
    "relogin", 
    "startListenCsisUpdate"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServerStatsMeta.as_changePeripheryFailedS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ServerStatsMeta"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServerStatsMeta.as_disableRoamingDDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, disable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ServerStatsMeta"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServerStatsMeta.as_getServersDPS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ServerStatsMeta"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServerStatsMeta.as_setSelectedServerIndexS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ServerStatsMeta"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServerStatsMeta.as_setServerStatsInfoS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltipFullData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ServerStatsMeta"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServerStatsMeta.as_setServerStatsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats, tooltipType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ServerStatsMeta"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServerStatsMeta.relogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ServerStatsMeta"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServerStatsMeta.startListenCsisUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, startListenCsis)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ServerStatsMeta"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider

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

### gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider._ServersDataProvider__checkPingForValidStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (incomeStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider._ServersDataProvider__clearLists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider._ServersDataProvider__getUpdatedPingStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pingStatus, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider._ServersDataProvider__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider._makeVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider.buildList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider.collection

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider.emptyItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider.getSelectedID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider.getSelectedIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider.getVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider.isColorBlind

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider.pyGetSelectedIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider.rebuildList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider.refreshRandomItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, indexes, items)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider.refreshSingleItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider.requestItemAtHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider"
}

**Additional Topics:** Client-Server Communication

### gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider.resetSelectedIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider.setSelectedID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.ServerStats._logger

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

### gui.Scaleform.daapi.view.lobby.ServerStats.g_preDefinedHosts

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

### gui.Scaleform.daapi.view.lobby.ServerStats.makeTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (header=, body=, note=, attention=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.ServerStats.showSimple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.ServerStats.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication

### gui.Scaleform.daapi.view.lobby.ServerStats.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.ServerStats.IServerStatsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.ServerStats.IServerStatsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ServerStats.IServerStatsController.getStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.IServerStatsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ServerStats.IServerStatsController.getFormattedStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats - **INHERITS** -> gui.Scaleform.daapi.view.meta.ServerStatsMeta.ServerStatsMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats._ServerStats__onServersUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats._updateCurrentServerInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats.relogin (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats._ServerStats__onRelogin (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats._updateRoamingCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats._updateServersList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats._ServerStats__onStatsReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ServerStats.ServerStats.startListenCsisUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider - **INHERITS** -> gui.Scaleform.framework.entities.DAAPIDataProvider.SortableDAAPIDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider.getVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider.setSelectedID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider._ServersDataProvider__checkPingForValidStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider.collection (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider.getSelectedID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider._ServersDataProvider__clearLists (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider.resetSelectedIndex (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider.requestItemAtHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider.isColorBlind (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider._makeVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider._ServersDataProvider__onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider.pyGetSelectedIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider._ServersDataProvider__getUpdatedPingStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider.refreshRandomItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider.buildList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider.getSelectedIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider.emptyItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider.refreshSingleItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ServerStats.ServersDataProvider.rebuildList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.ServerStats - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.ServerStats.ResSimpleDialogBuilder - **INHERITS** -> gui.impl.dialogs.builders.SimpleDialogBuilder (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.ServerStats.ResSimpleDialogBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ServerStats.ResSimpleDialogBuilder.setMessagesAndButtons (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.ServerStats - **IMPORTS** -> constants (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.ServerStats - **EXPOSES_RUNTIME_INSTANCE** -> predefined_hosts._PreDefinedHostList (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.ServerStats - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServerStatsMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServerStatsMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ServerStats.ServerStatsMeta.as_changePeripheryFailedS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServerStatsMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ServerStats.ServerStatsMeta.as_setSelectedServerIndexS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServerStatsMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ServerStats.ServerStatsMeta.as_getServersDPS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServerStatsMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ServerStats.ServerStatsMeta.relogin (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServerStatsMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ServerStats.ServerStatsMeta.startListenCsisUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServerStatsMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ServerStats.ServerStatsMeta.as_disableRoamingDDS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServerStatsMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ServerStats.ServerStatsMeta.as_setServerStatsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ServerStatsMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ServerStats.ServerStatsMeta.as_setServerStatsInfoS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.HOST_AVAILABILITY - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.ServerStats.DialogFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.ServerStats - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.initiateConnection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.isConnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.serverUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.setLastLogin (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.connectionMethod (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.isDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.areaID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.loginName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.disconnect (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.url (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.lastLoginName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.availableHosts (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.databaseID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.peripheryID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ServerStats.IConnectionManager.isStandalone (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.IReloginController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.ServerStats.IReloginController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ServerStats.IReloginController.doRelogin (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.IReloginController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.ServerStats.IReloginController.isActive (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.ServerStats.REQUEST_RATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.isReady (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.applySetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.packSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.getSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.storages (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.options (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.applySettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ServerStats.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats - **EXPOSES_RUNTIME_INSTANCE** -> gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.ServerStats.ILegacyListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyIntroListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.ServerStats.ILegacyListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ServerStats.ILegacyListener.onPropertyUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ILegacyListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ServerStats.ILegacyListener.onPlayerTeamNumberChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ILegacyListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ServerStats.ILegacyListener.onRostersChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ILegacyListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ServerStats.ILegacyListener.onPlayerStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ILegacyListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ServerStats.ILegacyListener.onSettingUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ILegacyListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ServerStats.ILegacyListener.onTeamStatesReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ILegacyListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ServerStats.ILegacyListener.onPlayerAdded (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ILegacyListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ServerStats.ILegacyListener.onPlayerRemoved (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats.ILegacyListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.ServerStats.ILegacyListener.onPlayerRosterChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ServerStats - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.ServerStats - **IMPORTS** -> BigWorld (Runtime module namespace reference)