# gui.Scaleform.daapi.view.servers_data_provider

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.servers_data_provider
- **Objects:** 84
- **Updated:** 2026-12-02 11:03:20

## Objects

### gui.Scaleform.daapi.view.servers_data_provider

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/servers_data_provider.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "AUTO_LOGIN_QUERY_URL", 
    "HOST_AVAILABILITY", 
    "IConnectionManager", 
    "ISettingsCore", 
    "PING_STATUSES", 
    "R", 
    "ServersDataProvider", 
    "SortableDAAPIDataProvider", 
    "_INDICATOR_STATUSES", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "formatPingStatus", 
    "g_preDefinedHosts", 
    "icons", 
    "logging"
  ]
}

### gui.Scaleform.daapi.view.servers_data_provider.AUTO_LOGIN_QUERY_URL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

auto.login.app:0000

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.servers_data_provider.HOST_AVAILABILITY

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

### gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager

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

### gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.areaID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager"
}

### gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.availableHosts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager"
}

### gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.checkClientServerVersions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientVersion, serverVersion)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager"
}

**Additional Topics:** Client-Server Communication

### gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.connectionMethod

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager"
}

### gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.databaseID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager"
}

### gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager"
}

### gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.initiateConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, password, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager"
}

### gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.isAvailablePeriphery

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager"
}

### gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager"
}

### gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.isDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager"
}

### gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.isStandalone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager"
}

### gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.lastLoginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager"
}

### gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.loginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager"
}

### gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.peripheryID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager"
}

### gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.peripheryRoutingGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager"
}

### gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.serverUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager"
}

### gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.serverUserNameShort

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager"
}

### gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.setKickedFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager"
}

### gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.setLastLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, email)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager"
}

### gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.setPeripheryRoutingGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routingGroup, availableHosts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager"
}

### gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.stopRetryConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager"
}

### gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.url

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager"
}

### gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore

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

### gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore"
}

### gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore"
}

### gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore"
}

### gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore"
}

### gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore"
}

### gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore"
}

### gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore"
}

### gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore"
}

### gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore"
}

### gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore"
}

### gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore"
}

### gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore"
}

### gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore"
}

### gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore"
}

### gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore"
}

### gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore"
}

### gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore"
}

### gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore"
}

### gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore"
}

### gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore"
}

### gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore"
}

### gui.Scaleform.daapi.view.servers_data_provider.PING_STATUSES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "NORM", 
    "REQUESTED", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.servers_data_provider.R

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

### gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider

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

### gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider._ServersDataProvider__checkPingForValidStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (incomeStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider"
}

### gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider._ServersDataProvider__clearLists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider"
}

### gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider._ServersDataProvider__getUpdatedPingStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pingStatus, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider"
}

### gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider._ServersDataProvider__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider"
}

### gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider._makeVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider"
}

### gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider.buildList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider"
}

### gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider"
}

### gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider.collection

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider"
}

### gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider.emptyItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider"
}

### gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider"
}

### gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider.getSelectedID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider"
}

### gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider.getSelectedIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider"
}

### gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider.getVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider"
}

### gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider.isColorBlind

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider"
}

### gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider.pyGetSelectedIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider"
}

### gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider.rebuildList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider"
}

### gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider.refreshRandomItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, indexes, items)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider"
}

### gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider.refreshSingleItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider"
}

### gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider.requestItemAtHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider"
}

**Additional Topics:** Client-Server Communication

### gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider.resetSelectedIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider"
}

### gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider.setSelectedID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider"
}

### gui.Scaleform.daapi.view.servers_data_provider.SortableDAAPIDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "getSelectedIdxHandler", 
    "pyGetSelectedIdx", 
    "pyRequestItemAt", 
    "pyRequestItemRange", 
    "pySortOn", 
    "sortOnHandler", 
    "sortedCollection"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.DAAPIDataProvider.DAAPIDataProvider"
  ]
}

### gui.Scaleform.daapi.view.servers_data_provider.SortableDAAPIDataProvider.getSelectedIdxHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.SortableDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.servers_data_provider.SortableDAAPIDataProvider.pyGetSelectedIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.SortableDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.servers_data_provider.SortableDAAPIDataProvider.pyRequestItemAt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.SortableDAAPIDataProvider"
}

**Additional Topics:** Client-Server Communication

### gui.Scaleform.daapi.view.servers_data_provider.SortableDAAPIDataProvider.pyRequestItemRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, startIndex, endIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.SortableDAAPIDataProvider"
}

**Additional Topics:** Client-Server Communication

### gui.Scaleform.daapi.view.servers_data_provider.SortableDAAPIDataProvider.pySortOn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fields, order)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.SortableDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.servers_data_provider.SortableDAAPIDataProvider.sortOnHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fieldName, options)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.SortableDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.servers_data_provider.SortableDAAPIDataProvider.sortedCollection

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.servers_data_provider.SortableDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.servers_data_provider._INDICATOR_STATUSES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "IGNORED", 
    "WAITING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.servers_data_provider._logger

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

### gui.Scaleform.daapi.view.servers_data_provider.formatPingStatus

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.servers_data_provider.g_preDefinedHosts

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

## Relationships

- gui.Scaleform.daapi.view.servers_data_provider.PING_STATUSES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.servers_data_provider - **EXPOSES_RUNTIME_INSTANCE** -> predefined_hosts._PreDefinedHostList (Instance found in module global namespace)
- gui.Scaleform.daapi.view.servers_data_provider - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.servers_data_provider - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.servers_data_provider - **IMPORTS** -> gui.shared.formatters.icons (Runtime module namespace reference)
- gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider - **INHERITS** -> gui.Scaleform.framework.entities.DAAPIDataProvider.SortableDAAPIDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider.getVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider.setSelectedID (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider._ServersDataProvider__checkPingForValidStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider.collection (Runtime property descriptor)
- gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider.getSelectedID (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider._ServersDataProvider__clearLists (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider.resetSelectedIndex (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider.requestItemAtHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider.isColorBlind (Runtime property descriptor)
- gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider._makeVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider._ServersDataProvider__onSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider.pyGetSelectedIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider._ServersDataProvider__getUpdatedPingStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider.refreshRandomItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider.buildList (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider.getSelectedIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider.emptyItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider.refreshSingleItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.servers_data_provider.ServersDataProvider.rebuildList (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.servers_data_provider.SortableDAAPIDataProvider - **INHERITS** -> gui.Scaleform.framework.entities.DAAPIDataProvider.DAAPIDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.servers_data_provider.SortableDAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.servers_data_provider.SortableDAAPIDataProvider.pyGetSelectedIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.SortableDAAPIDataProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.servers_data_provider.SortableDAAPIDataProvider.sortedCollection (Runtime property descriptor)
- gui.Scaleform.daapi.view.servers_data_provider.SortableDAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.servers_data_provider.SortableDAAPIDataProvider.pyRequestItemRange (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.SortableDAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.servers_data_provider.SortableDAAPIDataProvider.pySortOn (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.SortableDAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.servers_data_provider.SortableDAAPIDataProvider.pyRequestItemAt (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.SortableDAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.servers_data_provider.SortableDAAPIDataProvider.getSelectedIdxHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.SortableDAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.servers_data_provider.SortableDAAPIDataProvider.sortOnHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.servers_data_provider.HOST_AVAILABILITY - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.servers_data_provider._INDICATOR_STATUSES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.initiateConnection (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.isConnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.serverUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.setLastLogin (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.connectionMethod (Runtime property descriptor)
- gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.isDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.areaID (Runtime property descriptor)
- gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.loginName (Runtime property descriptor)
- gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.disconnect (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.url (Runtime property descriptor)
- gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.lastLoginName (Runtime property descriptor)
- gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.availableHosts (Runtime property descriptor)
- gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.databaseID (Runtime property descriptor)
- gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.peripheryID (Runtime property descriptor)
- gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.servers_data_provider.IConnectionManager.isStandalone (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.isReady (Runtime property descriptor)
- gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.applySetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.packSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.getSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.storages (Runtime property descriptor)
- gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.options (Runtime property descriptor)
- gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.applySettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.servers_data_provider.ISettingsCore.confirmChanges (Runtime class dictionary)