# gui.impl.lobby.page.server_info_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.page.server_info_presenter
- **Objects:** 90
- **Updated:** 2026-12-02 11:12:50

## Objects

### gui.impl.lobby.page.server_info_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/page/server_info_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "ColorBlindMode", 
    "IConnectionManager", 
    "ISettingsCore", 
    "PING_STATUSES", 
    "PingStatus", 
    "ServerInfoModel", 
    "ServerInfoPresenter", 
    "ViewComponent", 
    "_GUI_PING_STATUS", 
    "absolute_import", 
    "dependency", 
    "g_preDefinedHosts", 
    "settings_constants"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.page.server_info_presenter.ColorBlindMode

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "DISABLED", 
    "PROTANOPIA", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.page.server_info_presenter.ColorBlindMode._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ColorBlindMode"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.page.server_info_presenter.IConnectionManager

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.page.server_info_presenter.IConnectionManager.areaID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.server_info_presenter.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.page.server_info_presenter.IConnectionManager.availableHosts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.server_info_presenter.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.page.server_info_presenter.IConnectionManager.checkClientServerVersions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientVersion, serverVersion)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.page.server_info_presenter.IConnectionManager.connectionMethod

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.server_info_presenter.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.page.server_info_presenter.IConnectionManager.databaseID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.server_info_presenter.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.page.server_info_presenter.IConnectionManager.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.page.server_info_presenter.IConnectionManager.initiateConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, password, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.page.server_info_presenter.IConnectionManager.isAvailablePeriphery

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.page.server_info_presenter.IConnectionManager.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.page.server_info_presenter.IConnectionManager.isDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.page.server_info_presenter.IConnectionManager.isStandalone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.page.server_info_presenter.IConnectionManager.lastLoginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.server_info_presenter.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.page.server_info_presenter.IConnectionManager.loginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.server_info_presenter.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.page.server_info_presenter.IConnectionManager.peripheryID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.server_info_presenter.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.page.server_info_presenter.IConnectionManager.peripheryRoutingGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.server_info_presenter.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.page.server_info_presenter.IConnectionManager.serverUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.server_info_presenter.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.page.server_info_presenter.IConnectionManager.serverUserNameShort

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.server_info_presenter.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Networking and Protocols, Graphics and Rendering

### gui.impl.lobby.page.server_info_presenter.IConnectionManager.setKickedFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.page.server_info_presenter.IConnectionManager.setLastLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, email)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.page.server_info_presenter.IConnectionManager.setPeripheryRoutingGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routingGroup, availableHosts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.page.server_info_presenter.IConnectionManager.stopRetryConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.page.server_info_presenter.IConnectionManager.url

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.server_info_presenter.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Networking and Protocols

### gui.impl.lobby.page.server_info_presenter.ISettingsCore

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.page.server_info_presenter.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.page.server_info_presenter.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.page.server_info_presenter.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.page.server_info_presenter.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.page.server_info_presenter.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.page.server_info_presenter.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.page.server_info_presenter.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.page.server_info_presenter.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.page.server_info_presenter.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.page.server_info_presenter.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.page.server_info_presenter.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.page.server_info_presenter.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.page.server_info_presenter.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.page.server_info_presenter.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.page.server_info_presenter.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.page.server_info_presenter.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.page.server_info_presenter.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.page.server_info_presenter.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.page.server_info_presenter.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.page.server_info_presenter.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.page.server_info_presenter.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.page.server_info_presenter.PING_STATUSES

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.page.server_info_presenter.PingStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "NORM", 
    "REQUESTED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.page.server_info_presenter.PingStatus._member_type_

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
  "owner_class": "gui.impl.lobby.page.server_info_presenter.PingStatus"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.impl.lobby.page.server_info_presenter.ServerInfoModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getColorBlind", 
    "getServerName", 
    "getStatus", 
    "setColorBlind", 
    "setServerName", 
    "setStatus"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.page.server_info_presenter.ServerInfoModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ServerInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.page.server_info_presenter.ServerInfoModel.getColorBlind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ServerInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.page.server_info_presenter.ServerInfoModel.getServerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ServerInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.page.server_info_presenter.ServerInfoModel.getStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ServerInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.page.server_info_presenter.ServerInfoModel.setColorBlind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ServerInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.page.server_info_presenter.ServerInfoModel.setServerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ServerInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.page.server_info_presenter.ServerInfoModel.setStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ServerInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.page.server_info_presenter.ServerInfoPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_ServerInfoPresenter__connectionMgr", 
    "_ServerInfoPresenter__onServersUpdate", 
    "_ServerInfoPresenter__settingsCore", 
    "_ServerInfoPresenter__updateModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getColorBlindMode", 
    "_getEvents", 
    "_onLoading", 
    "_setColorblindSettings", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.page.server_info_presenter.ServerInfoPresenter._ServerInfoPresenter__onServersUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ServerInfoPresenter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.page.server_info_presenter.ServerInfoPresenter._ServerInfoPresenter__updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ServerInfoPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.page.server_info_presenter.ServerInfoPresenter._getColorBlindMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ServerInfoPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.page.server_info_presenter.ServerInfoPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ServerInfoPresenter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.page.server_info_presenter.ServerInfoPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ServerInfoPresenter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.page.server_info_presenter.ServerInfoPresenter._setColorblindSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ServerInfoPresenter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.page.server_info_presenter.ServerInfoPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ServerInfoPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.page.server_info_presenter.ViewComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.page.server_info_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ViewComponent"
}

### gui.impl.lobby.page.server_info_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ViewComponent"
}

### gui.impl.lobby.page.server_info_presenter.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ViewComponent"
}

### gui.impl.lobby.page.server_info_presenter.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ViewComponent"
}

### gui.impl.lobby.page.server_info_presenter.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ViewComponent"
}

### gui.impl.lobby.page.server_info_presenter.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ViewComponent"
}

### gui.impl.lobby.page.server_info_presenter.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ViewComponent"
}

### gui.impl.lobby.page.server_info_presenter.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ViewComponent"
}

### gui.impl.lobby.page.server_info_presenter.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ViewComponent"
}

### gui.impl.lobby.page.server_info_presenter.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ViewComponent"
}

### gui.impl.lobby.page.server_info_presenter.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ViewComponent"
}

### gui.impl.lobby.page.server_info_presenter.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ViewComponent"
}

### gui.impl.lobby.page.server_info_presenter.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ViewComponent"
}

### gui.impl.lobby.page.server_info_presenter.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ViewComponent"
}

### gui.impl.lobby.page.server_info_presenter.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ViewComponent"
}

### gui.impl.lobby.page.server_info_presenter.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ViewComponent"
}

### gui.impl.lobby.page.server_info_presenter.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ViewComponent"
}

### gui.impl.lobby.page.server_info_presenter.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ViewComponent"
}

### gui.impl.lobby.page.server_info_presenter.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ViewComponent"
}

### gui.impl.lobby.page.server_info_presenter.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ViewComponent"
}

### gui.impl.lobby.page.server_info_presenter.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.page.server_info_presenter.ViewComponent"
}

### gui.impl.lobby.page.server_info_presenter.g_preDefinedHosts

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
      "type": "__builtin__.int"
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

**Additional Topics:** Client-Server Communication, Equipment and Consumables

## Relationships

- gui.impl.lobby.page.server_info_presenter - **EXPOSES_RUNTIME_INSTANCE** -> predefined_hosts._PreDefinedHostList (Instance found in module global namespace)
- gui.impl.lobby.page.server_info_presenter.PING_STATUSES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.page.server_info_presenter.PingStatus - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.page.server_info_presenter.PingStatus - **DECLARES_METHOD** -> gui.impl.lobby.page.server_info_presenter.PingStatus._member_type_ (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ServerInfoModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.page.server_info_presenter.ServerInfoModel - **DECLARES_METHOD** -> gui.impl.lobby.page.server_info_presenter.ServerInfoModel.setColorBlind (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ServerInfoModel - **DECLARES_METHOD** -> gui.impl.lobby.page.server_info_presenter.ServerInfoModel._initialize (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ServerInfoModel - **DECLARES_METHOD** -> gui.impl.lobby.page.server_info_presenter.ServerInfoModel.getStatus (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ServerInfoModel - **DECLARES_METHOD** -> gui.impl.lobby.page.server_info_presenter.ServerInfoModel.setServerName (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ServerInfoModel - **DECLARES_METHOD** -> gui.impl.lobby.page.server_info_presenter.ServerInfoModel.getColorBlind (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ServerInfoModel - **DECLARES_METHOD** -> gui.impl.lobby.page.server_info_presenter.ServerInfoModel.getServerName (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ServerInfoModel - **DECLARES_METHOD** -> gui.impl.lobby.page.server_info_presenter.ServerInfoModel.setStatus (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.page.server_info_presenter.ColorBlindMode - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.page.server_info_presenter.ColorBlindMode - **DECLARES_METHOD** -> gui.impl.lobby.page.server_info_presenter.ColorBlindMode._member_type_ (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ServerInfoPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.page.server_info_presenter.ServerInfoPresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.server_info_presenter.ServerInfoPresenter._getColorBlindMode (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ServerInfoPresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.server_info_presenter.ServerInfoPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ServerInfoPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.page.server_info_presenter.ServerInfoPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.page.server_info_presenter.ServerInfoPresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.server_info_presenter.ServerInfoPresenter._setColorblindSettings (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ServerInfoPresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.server_info_presenter.ServerInfoPresenter._ServerInfoPresenter__updateModel (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ServerInfoPresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.server_info_presenter.ServerInfoPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ServerInfoPresenter - **DECLARES_METHOD** -> gui.impl.lobby.page.server_info_presenter.ServerInfoPresenter._ServerInfoPresenter__onServersUpdate (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.page.server_info_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.server_info_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.server_info_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.server_info_presenter.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.server_info_presenter.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.server_info_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.page.server_info_presenter.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.page.server_info_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.server_info_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.server_info_presenter.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.server_info_presenter.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.server_info_presenter.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.server_info_presenter.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.server_info_presenter.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.server_info_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.server_info_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.server_info_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.server_info_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.server_info_presenter.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.page.server_info_presenter.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.page.server_info_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.server_info_presenter.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.server_info_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.page.server_info_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.IConnectionManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.page.server_info_presenter.IConnectionManager - **DECLARES_METHOD** -> gui.impl.lobby.page.server_info_presenter.IConnectionManager.initiateConnection (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.IConnectionManager - **DECLARES_METHOD** -> gui.impl.lobby.page.server_info_presenter.IConnectionManager.isConnected (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.IConnectionManager - **DECLARES_PROPERTY** -> gui.impl.lobby.page.server_info_presenter.IConnectionManager.serverUserName (Runtime property descriptor)
- gui.impl.lobby.page.server_info_presenter.IConnectionManager - **DECLARES_METHOD** -> gui.impl.lobby.page.server_info_presenter.IConnectionManager.setLastLogin (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.IConnectionManager - **DECLARES_PROPERTY** -> gui.impl.lobby.page.server_info_presenter.IConnectionManager.connectionMethod (Runtime property descriptor)
- gui.impl.lobby.page.server_info_presenter.IConnectionManager - **DECLARES_METHOD** -> gui.impl.lobby.page.server_info_presenter.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.IConnectionManager - **DECLARES_PROPERTY** -> gui.impl.lobby.page.server_info_presenter.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- gui.impl.lobby.page.server_info_presenter.IConnectionManager - **DECLARES_PROPERTY** -> gui.impl.lobby.page.server_info_presenter.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- gui.impl.lobby.page.server_info_presenter.IConnectionManager - **DECLARES_METHOD** -> gui.impl.lobby.page.server_info_presenter.IConnectionManager.isDisconnected (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.IConnectionManager - **DECLARES_PROPERTY** -> gui.impl.lobby.page.server_info_presenter.IConnectionManager.areaID (Runtime property descriptor)
- gui.impl.lobby.page.server_info_presenter.IConnectionManager - **DECLARES_PROPERTY** -> gui.impl.lobby.page.server_info_presenter.IConnectionManager.loginName (Runtime property descriptor)
- gui.impl.lobby.page.server_info_presenter.IConnectionManager - **DECLARES_METHOD** -> gui.impl.lobby.page.server_info_presenter.IConnectionManager.disconnect (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.IConnectionManager - **DECLARES_METHOD** -> gui.impl.lobby.page.server_info_presenter.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.IConnectionManager - **DECLARES_PROPERTY** -> gui.impl.lobby.page.server_info_presenter.IConnectionManager.url (Runtime property descriptor)
- gui.impl.lobby.page.server_info_presenter.IConnectionManager - **DECLARES_METHOD** -> gui.impl.lobby.page.server_info_presenter.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.IConnectionManager - **DECLARES_PROPERTY** -> gui.impl.lobby.page.server_info_presenter.IConnectionManager.lastLoginName (Runtime property descriptor)
- gui.impl.lobby.page.server_info_presenter.IConnectionManager - **DECLARES_PROPERTY** -> gui.impl.lobby.page.server_info_presenter.IConnectionManager.availableHosts (Runtime property descriptor)
- gui.impl.lobby.page.server_info_presenter.IConnectionManager - **DECLARES_METHOD** -> gui.impl.lobby.page.server_info_presenter.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.IConnectionManager - **DECLARES_PROPERTY** -> gui.impl.lobby.page.server_info_presenter.IConnectionManager.databaseID (Runtime property descriptor)
- gui.impl.lobby.page.server_info_presenter.IConnectionManager - **DECLARES_METHOD** -> gui.impl.lobby.page.server_info_presenter.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.IConnectionManager - **DECLARES_PROPERTY** -> gui.impl.lobby.page.server_info_presenter.IConnectionManager.peripheryID (Runtime property descriptor)
- gui.impl.lobby.page.server_info_presenter.IConnectionManager - **DECLARES_METHOD** -> gui.impl.lobby.page.server_info_presenter.IConnectionManager.isStandalone (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.page.server_info_presenter.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.page.server_info_presenter.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.page.server_info_presenter.ISettingsCore.isReady (Runtime property descriptor)
- gui.impl.lobby.page.server_info_presenter.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.page.server_info_presenter.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.page.server_info_presenter.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.page.server_info_presenter.ISettingsCore.applySetting (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.page.server_info_presenter.ISettingsCore.fini (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.page.server_info_presenter.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.page.server_info_presenter.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.impl.lobby.page.server_info_presenter.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.page.server_info_presenter.ISettingsCore.packSettings (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.page.server_info_presenter.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.page.server_info_presenter.ISettingsCore.clear (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.page.server_info_presenter.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.impl.lobby.page.server_info_presenter.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.page.server_info_presenter.ISettingsCore.init (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.page.server_info_presenter.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.page.server_info_presenter.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.page.server_info_presenter.ISettingsCore.getSetting (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.page.server_info_presenter.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.page.server_info_presenter.ISettingsCore.storages (Runtime property descriptor)
- gui.impl.lobby.page.server_info_presenter.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.page.server_info_presenter.ISettingsCore.options (Runtime property descriptor)
- gui.impl.lobby.page.server_info_presenter.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.page.server_info_presenter.ISettingsCore.applySettings (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.page.server_info_presenter.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.impl.lobby.page.server_info_presenter - **IMPORTS** -> account_helpers.settings_core.settings_constants (Runtime module namespace reference)