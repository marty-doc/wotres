# uilogging.core.logger

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Logging and Diagnostics
- **Identifier:** REPL://module/uilogging.core.logger
- **Objects:** 121
- **Updated:** 2026-12-02 11:23:12

## Objects

### uilogging.core.logger

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/uilogging/core/logger.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "BattleReplay", 
    "DEFAULT_LOGGER_NAME", 
    "Delayer", 
    "ENSURE_SESSION_TICK", 
    "IConnectionManager", 
    "ILobbyContext", 
    "IUILoggingCore", 
    "LogHandler", 
    "LogLevels", 
    "LogRecord", 
    "UILoggingCore", 
    "absolute_import", 
    "convertEnum", 
    "dependency", 
    "getPlayerDatabaseID", 
    "getWithContext", 
    "noexcept", 
    "playerEvents", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables

### uilogging.core.logger.DEFAULT_LOGGER_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

UI_LOG

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### uilogging.core.logger.Delayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_call", 
    "_callbackId", 
    "_destroyed", 
    "destroy"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Timers and Scheduling

### uilogging.core.logger.Delayer._call

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.logger.Delayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Timers and Scheduling

### uilogging.core.logger.Delayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.logger.Delayer"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Timers and Scheduling

### uilogging.core.logger.ENSURE_SESSION_TICK

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, Timers and Scheduling

### uilogging.core.logger.IConnectionManager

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

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### uilogging.core.logger.IConnectionManager.areaID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.core.logger.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### uilogging.core.logger.IConnectionManager.availableHosts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.core.logger.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### uilogging.core.logger.IConnectionManager.checkClientServerVersions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientVersion, serverVersion)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.logger.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Networking and Protocols

### uilogging.core.logger.IConnectionManager.connectionMethod

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.core.logger.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### uilogging.core.logger.IConnectionManager.databaseID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.core.logger.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### uilogging.core.logger.IConnectionManager.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.logger.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### uilogging.core.logger.IConnectionManager.initiateConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, password, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.logger.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### uilogging.core.logger.IConnectionManager.isAvailablePeriphery

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.logger.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### uilogging.core.logger.IConnectionManager.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.logger.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### uilogging.core.logger.IConnectionManager.isDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.logger.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### uilogging.core.logger.IConnectionManager.isStandalone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.logger.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### uilogging.core.logger.IConnectionManager.lastLoginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.core.logger.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### uilogging.core.logger.IConnectionManager.loginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.core.logger.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### uilogging.core.logger.IConnectionManager.peripheryID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.core.logger.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### uilogging.core.logger.IConnectionManager.peripheryRoutingGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.core.logger.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### uilogging.core.logger.IConnectionManager.serverUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.core.logger.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Networking and Protocols

### uilogging.core.logger.IConnectionManager.serverUserNameShort

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.core.logger.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Networking and Protocols, Graphics and Rendering

### uilogging.core.logger.IConnectionManager.setKickedFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.logger.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Networking and Protocols

### uilogging.core.logger.IConnectionManager.setLastLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, email)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.logger.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### uilogging.core.logger.IConnectionManager.setPeripheryRoutingGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routingGroup, availableHosts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.logger.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### uilogging.core.logger.IConnectionManager.stopRetryConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.logger.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### uilogging.core.logger.IConnectionManager.url

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.core.logger.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### uilogging.core.logger.ILobbyContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### uilogging.core.logger.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.logger.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### uilogging.core.logger.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.logger.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### uilogging.core.logger.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.logger.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### uilogging.core.logger.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.logger.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### uilogging.core.logger.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.core.logger.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### uilogging.core.logger.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.logger.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### uilogging.core.logger.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.logger.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### uilogging.core.logger.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.logger.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### uilogging.core.logger.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.logger.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### uilogging.core.logger.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.logger.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### uilogging.core.logger.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.logger.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Localization and Text

### uilogging.core.logger.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.logger.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### uilogging.core.logger.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.logger.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### uilogging.core.logger.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.logger.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### uilogging.core.logger.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.logger.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### uilogging.core.logger.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.logger.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### uilogging.core.logger.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.logger.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### uilogging.core.logger.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.logger.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Resources and Configuration

### uilogging.core.logger.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.logger.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### uilogging.core.logger.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.logger.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### uilogging.core.logger.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.logger.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### uilogging.core.logger.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.logger.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### uilogging.core.logger.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.logger.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### uilogging.core.logger.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.logger.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### uilogging.core.logger.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.core.logger.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### uilogging.core.logger.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.logger.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### uilogging.core.logger.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.logger.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### uilogging.core.logger.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.logger.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### uilogging.core.logger.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.logger.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### uilogging.core.logger.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.logger.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Resources and Configuration

### uilogging.core.logger.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.logger.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### uilogging.core.logger.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.logger.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### uilogging.core.logger.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.logger.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### uilogging.core.logger.IUILoggingCore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ensureSession", 
    "fini", 
    "init", 
    "isFeatureEnabled", 
    "log", 
    "logImmediately", 
    "send", 
    "start"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### uilogging.core.logger.IUILoggingCore.ensureSession

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.logger.IUILoggingCore"
}

**Additional Topics:** Equipment and Consumables

### uilogging.core.logger.IUILoggingCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.logger.IUILoggingCore"
}

**Additional Topics:** Equipment and Consumables

### uilogging.core.logger.IUILoggingCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.logger.IUILoggingCore"
}

**Additional Topics:** Equipment and Consumables

### uilogging.core.logger.IUILoggingCore.isFeatureEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, feature)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.logger.IUILoggingCore"
}

**Additional Topics:** Equipment and Consumables

### uilogging.core.logger.IUILoggingCore.log

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, feature, group, action, loglevel, **params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.logger.IUILoggingCore"
}

### uilogging.core.logger.IUILoggingCore.logImmediately

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, feature, group, action, loglevel, **params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.logger.IUILoggingCore"
}

**Additional Topics:** Equipment and Consumables

### uilogging.core.logger.IUILoggingCore.send

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.logger.IUILoggingCore"
}

**Additional Topics:** Equipment and Consumables

### uilogging.core.logger.IUILoggingCore.start

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.logger.IUILoggingCore"
}

**Additional Topics:** Equipment and Consumables

### uilogging.core.logger.LogHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_getSession", 
    "_isPlayer", 
    "_periodicSend", 
    "_receive", 
    "_send", 
    "_startSender", 
    "_stopSender", 
    "_tryToSendBatch", 
    "add", 
    "destroy", 
    "destroyed", 
    "getSessionLifetime", 
    "isFeatureEnabled", 
    "logImmediately", 
    "startSender"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### uilogging.core.logger.LogHandler._getSession

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.logger.LogHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### uilogging.core.logger.LogHandler._isPlayer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.core.logger.LogHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### uilogging.core.logger.LogHandler._periodicSend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.logger.LogHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Timers and Scheduling

### uilogging.core.logger.LogHandler._receive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.logger.LogHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### uilogging.core.logger.LogHandler._send

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.logger.LogHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### uilogging.core.logger.LogHandler._startSender

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.logger.LogHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### uilogging.core.logger.LogHandler._stopSender

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.logger.LogHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### uilogging.core.logger.LogHandler._tryToSendBatch

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.logger.LogHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### uilogging.core.logger.LogHandler.add

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.logger.LogHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### uilogging.core.logger.LogHandler.destroy

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.logger.LogHandler"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Events and Handlers

### uilogging.core.logger.LogHandler.destroyed

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.core.logger.LogHandler"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Events and Handlers

### uilogging.core.logger.LogHandler.getSessionLifetime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.logger.LogHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### uilogging.core.logger.LogHandler.isFeatureEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.logger.LogHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### uilogging.core.logger.LogHandler.logImmediately

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.logger.LogHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### uilogging.core.logger.LogHandler.startSender

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.logger.LogHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### uilogging.core.logger.LogLevels

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "DEBUG", 
    "INFO", 
    "NOTSET", 
    "WARNING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### uilogging.core.logger.LogRecord

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_properties", 
    "action", 
    "broken", 
    "feature", 
    "group", 
    "level", 
    "partnerID", 
    "time", 
    "toDict"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### uilogging.core.logger.LogRecord.action

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.core.logger.LogRecord"
}

**Additional Topics:** Equipment and Consumables

### uilogging.core.logger.LogRecord.broken

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.core.logger.LogRecord"
}

**Additional Topics:** Equipment and Consumables

### uilogging.core.logger.LogRecord.feature

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.core.logger.LogRecord"
}

**Additional Topics:** Equipment and Consumables

### uilogging.core.logger.LogRecord.group

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.core.logger.LogRecord"
}

**Additional Topics:** Equipment and Consumables

### uilogging.core.logger.LogRecord.level

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.core.logger.LogRecord"
}

**Additional Topics:** Equipment and Consumables

### uilogging.core.logger.LogRecord.partnerID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.core.logger.LogRecord"
}

**Additional Topics:** Equipment and Consumables

### uilogging.core.logger.LogRecord.time

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.core.logger.LogRecord"
}

**Additional Topics:** Equipment and Consumables

### uilogging.core.logger.LogRecord.toDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.logger.LogRecord"
}

**Additional Topics:** Equipment and Consumables

### uilogging.core.logger.UILoggingCore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_connectionMgr", 
    "_createLogRecord", 
    "_disabled", 
    "_getSessionLifetime", 
    "_isEnabled", 
    "_lobbyContext", 
    "_shutdown", 
    "_start", 
    "_startSessionKeeper", 
    "_stop", 
    "_stopSessionKeeper", 
    "ensureSession", 
    "fini", 
    "init", 
    "isFeatureEnabled", 
    "log", 
    "logImmediately", 
    "send", 
    "start"
  ], 
  "bases": [
    "skeletons.ui_logging.IUILoggingCore"
  ]
}

**Additional Topics:** Equipment and Consumables

### uilogging.core.logger.UILoggingCore._createLogRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, feature, group, action, loglevel, **params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.logger.UILoggingCore"
}

**Additional Topics:** Equipment and Consumables

### uilogging.core.logger.UILoggingCore._disabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.core.logger.UILoggingCore"
}

**Additional Topics:** Equipment and Consumables

### uilogging.core.logger.UILoggingCore._getSessionLifetime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.logger.UILoggingCore"
}

**Additional Topics:** Equipment and Consumables

### uilogging.core.logger.UILoggingCore._isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.core.logger.UILoggingCore"
}

**Additional Topics:** Equipment and Consumables

### uilogging.core.logger.UILoggingCore._shutdown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.logger.UILoggingCore"
}

**Additional Topics:** Equipment and Consumables

### uilogging.core.logger.UILoggingCore._start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.logger.UILoggingCore"
}

**Additional Topics:** Equipment and Consumables

### uilogging.core.logger.UILoggingCore._startSessionKeeper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.logger.UILoggingCore"
}

**Additional Topics:** Equipment and Consumables

### uilogging.core.logger.UILoggingCore._stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.logger.UILoggingCore"
}

**Additional Topics:** Equipment and Consumables

### uilogging.core.logger.UILoggingCore._stopSessionKeeper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.logger.UILoggingCore"
}

**Additional Topics:** Equipment and Consumables

### uilogging.core.logger.UILoggingCore.ensureSession

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.logger.UILoggingCore"
}

**Additional Topics:** Equipment and Consumables

### uilogging.core.logger.UILoggingCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.logger.UILoggingCore"
}

**Additional Topics:** Equipment and Consumables

### uilogging.core.logger.UILoggingCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.logger.UILoggingCore"
}

**Additional Topics:** Equipment and Consumables

### uilogging.core.logger.UILoggingCore.isFeatureEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, feature)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.logger.UILoggingCore"
}

**Additional Topics:** Equipment and Consumables

### uilogging.core.logger.UILoggingCore.log

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.logger.UILoggingCore"
}

### uilogging.core.logger.UILoggingCore.logImmediately

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.logger.UILoggingCore"
}

**Additional Topics:** Equipment and Consumables

### uilogging.core.logger.UILoggingCore.send

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.logger.UILoggingCore"
}

**Additional Topics:** Equipment and Consumables

### uilogging.core.logger.UILoggingCore.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.core.logger.UILoggingCore"
}

**Additional Topics:** Equipment and Consumables

### uilogging.core.logger.convertEnum

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### uilogging.core.logger.getPlayerDatabaseID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### uilogging.core.logger.getWithContext

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### uilogging.core.logger.noexcept

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### uilogging.core.logger.playerEvents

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

**Additional Topics:** Equipment and Consumables, Events and Handlers

## Relationships

- uilogging.core.logger.LogHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- uilogging.core.logger.LogHandler - **DECLARES_PROPERTY** -> uilogging.core.logger.LogHandler._isPlayer (Runtime property descriptor)
- uilogging.core.logger.LogHandler - **DECLARES_METHOD** -> uilogging.core.logger.LogHandler._getSession (Runtime class dictionary)
- uilogging.core.logger.LogHandler - **DECLARES_METHOD** -> uilogging.core.logger.LogHandler._stopSender (Runtime class dictionary)
- uilogging.core.logger.LogHandler - **DECLARES_METHOD** -> uilogging.core.logger.LogHandler._periodicSend (Runtime class dictionary)
- uilogging.core.logger.LogHandler - **DECLARES_METHOD** -> uilogging.core.logger.LogHandler._receive (Runtime class dictionary)
- uilogging.core.logger.LogHandler - **DECLARES_METHOD** -> uilogging.core.logger.LogHandler.startSender (Runtime class dictionary)
- uilogging.core.logger.LogHandler - **DECLARES_METHOD** -> uilogging.core.logger.LogHandler.isFeatureEnabled (Runtime class dictionary)
- uilogging.core.logger.LogHandler - **DECLARES_METHOD** -> uilogging.core.logger.LogHandler._startSender (Runtime class dictionary)
- uilogging.core.logger.LogHandler - **DECLARES_METHOD** -> uilogging.core.logger.LogHandler.getSessionLifetime (Runtime class dictionary)
- uilogging.core.logger.LogHandler - **DECLARES_METHOD** -> uilogging.core.logger.LogHandler._tryToSendBatch (Runtime class dictionary)
- uilogging.core.logger.LogHandler - **DECLARES_PROPERTY** -> uilogging.core.logger.LogHandler.destroyed (Runtime property descriptor)
- uilogging.core.logger.LogHandler - **DECLARES_METHOD** -> uilogging.core.logger.LogHandler._send (Runtime class dictionary)
- uilogging.core.logger.LogHandler - **DECLARES_METHOD** -> uilogging.core.logger.LogHandler.add (Runtime class dictionary)
- uilogging.core.logger.LogHandler - **DECLARES_METHOD** -> uilogging.core.logger.LogHandler.destroy (Runtime class dictionary)
- uilogging.core.logger.LogHandler - **DECLARES_METHOD** -> uilogging.core.logger.LogHandler.logImmediately (Runtime class dictionary)
- uilogging.core.logger.LogLevels - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- uilogging.core.logger.IUILoggingCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- uilogging.core.logger.IUILoggingCore - **DECLARES_METHOD** -> uilogging.core.logger.IUILoggingCore.isFeatureEnabled (Runtime class dictionary)
- uilogging.core.logger.IUILoggingCore - **DECLARES_METHOD** -> uilogging.core.logger.IUILoggingCore.log (Runtime class dictionary)
- uilogging.core.logger.IUILoggingCore - **DECLARES_METHOD** -> uilogging.core.logger.IUILoggingCore.send (Runtime class dictionary)
- uilogging.core.logger.IUILoggingCore - **DECLARES_METHOD** -> uilogging.core.logger.IUILoggingCore.fini (Runtime class dictionary)
- uilogging.core.logger.IUILoggingCore - **DECLARES_METHOD** -> uilogging.core.logger.IUILoggingCore.start (Runtime class dictionary)
- uilogging.core.logger.IUILoggingCore - **DECLARES_METHOD** -> uilogging.core.logger.IUILoggingCore.init (Runtime class dictionary)
- uilogging.core.logger.IUILoggingCore - **DECLARES_METHOD** -> uilogging.core.logger.IUILoggingCore.ensureSession (Runtime class dictionary)
- uilogging.core.logger.IUILoggingCore - **DECLARES_METHOD** -> uilogging.core.logger.IUILoggingCore.logImmediately (Runtime class dictionary)
- uilogging.core.logger - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- uilogging.core.logger - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- uilogging.core.logger - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- uilogging.core.logger.LogRecord - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- uilogging.core.logger.LogRecord - **DECLARES_PROPERTY** -> uilogging.core.logger.LogRecord.group (Runtime property descriptor)
- uilogging.core.logger.LogRecord - **DECLARES_PROPERTY** -> uilogging.core.logger.LogRecord.level (Runtime property descriptor)
- uilogging.core.logger.LogRecord - **DECLARES_PROPERTY** -> uilogging.core.logger.LogRecord.feature (Runtime property descriptor)
- uilogging.core.logger.LogRecord - **DECLARES_PROPERTY** -> uilogging.core.logger.LogRecord.broken (Runtime property descriptor)
- uilogging.core.logger.LogRecord - **DECLARES_PROPERTY** -> uilogging.core.logger.LogRecord.partnerID (Runtime property descriptor)
- uilogging.core.logger.LogRecord - **DECLARES_PROPERTY** -> uilogging.core.logger.LogRecord.time (Runtime property descriptor)
- uilogging.core.logger.LogRecord - **DECLARES_PROPERTY** -> uilogging.core.logger.LogRecord.action (Runtime property descriptor)
- uilogging.core.logger.LogRecord - **DECLARES_METHOD** -> uilogging.core.logger.LogRecord.toDict (Runtime class dictionary)
- uilogging.core.logger.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- uilogging.core.logger.ILobbyContext - **DECLARES_METHOD** -> uilogging.core.logger.ILobbyContext.getCredentials (Runtime class dictionary)
- uilogging.core.logger.ILobbyContext - **DECLARES_METHOD** -> uilogging.core.logger.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- uilogging.core.logger.ILobbyContext - **DECLARES_METHOD** -> uilogging.core.logger.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- uilogging.core.logger.ILobbyContext - **DECLARES_METHOD** -> uilogging.core.logger.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- uilogging.core.logger.ILobbyContext - **DECLARES_METHOD** -> uilogging.core.logger.ILobbyContext.getRegionCode (Runtime class dictionary)
- uilogging.core.logger.ILobbyContext - **DECLARES_METHOD** -> uilogging.core.logger.ILobbyContext.getServerSettings (Runtime class dictionary)
- uilogging.core.logger.ILobbyContext - **DECLARES_PROPERTY** -> uilogging.core.logger.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- uilogging.core.logger.ILobbyContext - **DECLARES_METHOD** -> uilogging.core.logger.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- uilogging.core.logger.ILobbyContext - **DECLARES_METHOD** -> uilogging.core.logger.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- uilogging.core.logger.ILobbyContext - **DECLARES_METHOD** -> uilogging.core.logger.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- uilogging.core.logger.ILobbyContext - **DECLARES_METHOD** -> uilogging.core.logger.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- uilogging.core.logger.ILobbyContext - **DECLARES_METHOD** -> uilogging.core.logger.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- uilogging.core.logger.ILobbyContext - **DECLARES_METHOD** -> uilogging.core.logger.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- uilogging.core.logger.ILobbyContext - **DECLARES_METHOD** -> uilogging.core.logger.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- uilogging.core.logger.ILobbyContext - **DECLARES_METHOD** -> uilogging.core.logger.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- uilogging.core.logger.ILobbyContext - **DECLARES_METHOD** -> uilogging.core.logger.ILobbyContext.isAccountComplete (Runtime class dictionary)
- uilogging.core.logger.ILobbyContext - **DECLARES_METHOD** -> uilogging.core.logger.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- uilogging.core.logger.ILobbyContext - **DECLARES_METHOD** -> uilogging.core.logger.ILobbyContext.getPeripheryName (Runtime class dictionary)
- uilogging.core.logger.ILobbyContext - **DECLARES_METHOD** -> uilogging.core.logger.ILobbyContext.setCredentials (Runtime class dictionary)
- uilogging.core.logger.ILobbyContext - **DECLARES_METHOD** -> uilogging.core.logger.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- uilogging.core.logger.ILobbyContext - **DECLARES_METHOD** -> uilogging.core.logger.ILobbyContext.update (Runtime class dictionary)
- uilogging.core.logger.ILobbyContext - **DECLARES_METHOD** -> uilogging.core.logger.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- uilogging.core.logger.ILobbyContext - **DECLARES_METHOD** -> uilogging.core.logger.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- uilogging.core.logger.ILobbyContext - **DECLARES_METHOD** -> uilogging.core.logger.ILobbyContext.setServerSettings (Runtime class dictionary)
- uilogging.core.logger.ILobbyContext - **DECLARES_METHOD** -> uilogging.core.logger.ILobbyContext.setAccountComplete (Runtime class dictionary)
- uilogging.core.logger.ILobbyContext - **DECLARES_METHOD** -> uilogging.core.logger.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- uilogging.core.logger.ILobbyContext - **DECLARES_METHOD** -> uilogging.core.logger.ILobbyContext.getBattlesCount (Runtime class dictionary)
- uilogging.core.logger.ILobbyContext - **DECLARES_METHOD** -> uilogging.core.logger.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- uilogging.core.logger.ILobbyContext - **DECLARES_METHOD** -> uilogging.core.logger.ILobbyContext.clear (Runtime class dictionary)
- uilogging.core.logger.ILobbyContext - **DECLARES_METHOD** -> uilogging.core.logger.ILobbyContext.getGuiCtx (Runtime class dictionary)
- uilogging.core.logger.ILobbyContext - **DECLARES_METHOD** -> uilogging.core.logger.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- uilogging.core.logger.ILobbyContext - **DECLARES_PROPERTY** -> uilogging.core.logger.ILobbyContext.collectUiStats (Runtime property descriptor)
- uilogging.core.logger.ILobbyContext - **DECLARES_METHOD** -> uilogging.core.logger.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- uilogging.core.logger - **IMPORTS** -> typing (Runtime module namespace reference)
- uilogging.core.logger.Delayer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- uilogging.core.logger.Delayer - **DECLARES_METHOD** -> uilogging.core.logger.Delayer.destroy (Runtime class dictionary)
- uilogging.core.logger.Delayer - **DECLARES_METHOD** -> uilogging.core.logger.Delayer._call (Runtime class dictionary)
- uilogging.core.logger.IConnectionManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- uilogging.core.logger.IConnectionManager - **DECLARES_METHOD** -> uilogging.core.logger.IConnectionManager.initiateConnection (Runtime class dictionary)
- uilogging.core.logger.IConnectionManager - **DECLARES_METHOD** -> uilogging.core.logger.IConnectionManager.isConnected (Runtime class dictionary)
- uilogging.core.logger.IConnectionManager - **DECLARES_PROPERTY** -> uilogging.core.logger.IConnectionManager.serverUserName (Runtime property descriptor)
- uilogging.core.logger.IConnectionManager - **DECLARES_METHOD** -> uilogging.core.logger.IConnectionManager.setLastLogin (Runtime class dictionary)
- uilogging.core.logger.IConnectionManager - **DECLARES_PROPERTY** -> uilogging.core.logger.IConnectionManager.connectionMethod (Runtime property descriptor)
- uilogging.core.logger.IConnectionManager - **DECLARES_METHOD** -> uilogging.core.logger.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- uilogging.core.logger.IConnectionManager - **DECLARES_PROPERTY** -> uilogging.core.logger.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- uilogging.core.logger.IConnectionManager - **DECLARES_PROPERTY** -> uilogging.core.logger.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- uilogging.core.logger.IConnectionManager - **DECLARES_METHOD** -> uilogging.core.logger.IConnectionManager.isDisconnected (Runtime class dictionary)
- uilogging.core.logger.IConnectionManager - **DECLARES_PROPERTY** -> uilogging.core.logger.IConnectionManager.areaID (Runtime property descriptor)
- uilogging.core.logger.IConnectionManager - **DECLARES_PROPERTY** -> uilogging.core.logger.IConnectionManager.loginName (Runtime property descriptor)
- uilogging.core.logger.IConnectionManager - **DECLARES_METHOD** -> uilogging.core.logger.IConnectionManager.disconnect (Runtime class dictionary)
- uilogging.core.logger.IConnectionManager - **DECLARES_METHOD** -> uilogging.core.logger.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- uilogging.core.logger.IConnectionManager - **DECLARES_PROPERTY** -> uilogging.core.logger.IConnectionManager.url (Runtime property descriptor)
- uilogging.core.logger.IConnectionManager - **DECLARES_METHOD** -> uilogging.core.logger.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- uilogging.core.logger.IConnectionManager - **DECLARES_PROPERTY** -> uilogging.core.logger.IConnectionManager.lastLoginName (Runtime property descriptor)
- uilogging.core.logger.IConnectionManager - **DECLARES_PROPERTY** -> uilogging.core.logger.IConnectionManager.availableHosts (Runtime property descriptor)
- uilogging.core.logger.IConnectionManager - **DECLARES_METHOD** -> uilogging.core.logger.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- uilogging.core.logger.IConnectionManager - **DECLARES_PROPERTY** -> uilogging.core.logger.IConnectionManager.databaseID (Runtime property descriptor)
- uilogging.core.logger.IConnectionManager - **DECLARES_METHOD** -> uilogging.core.logger.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- uilogging.core.logger.IConnectionManager - **DECLARES_PROPERTY** -> uilogging.core.logger.IConnectionManager.peripheryID (Runtime property descriptor)
- uilogging.core.logger.IConnectionManager - **DECLARES_METHOD** -> uilogging.core.logger.IConnectionManager.isStandalone (Runtime class dictionary)
- uilogging.core.logger.UILoggingCore - **INHERITS** -> skeletons.ui_logging.IUILoggingCore (Runtime class __bases__)
- uilogging.core.logger.UILoggingCore - **DECLARES_METHOD** -> uilogging.core.logger.UILoggingCore._getSessionLifetime (Runtime class dictionary)
- uilogging.core.logger.UILoggingCore - **DECLARES_METHOD** -> uilogging.core.logger.UILoggingCore.fini (Runtime class dictionary)
- uilogging.core.logger.UILoggingCore - **DECLARES_METHOD** -> uilogging.core.logger.UILoggingCore._stopSessionKeeper (Runtime class dictionary)
- uilogging.core.logger.UILoggingCore - **DECLARES_PROPERTY** -> uilogging.core.logger.UILoggingCore._isEnabled (Runtime property descriptor)
- uilogging.core.logger.UILoggingCore - **DECLARES_METHOD** -> uilogging.core.logger.UILoggingCore._stop (Runtime class dictionary)
- uilogging.core.logger.UILoggingCore - **DECLARES_METHOD** -> uilogging.core.logger.UILoggingCore._createLogRecord (Runtime class dictionary)
- uilogging.core.logger.UILoggingCore - **DECLARES_METHOD** -> uilogging.core.logger.UILoggingCore.ensureSession (Runtime class dictionary)
- uilogging.core.logger.UILoggingCore - **DECLARES_METHOD** -> uilogging.core.logger.UILoggingCore._start (Runtime class dictionary)
- uilogging.core.logger.UILoggingCore - **DECLARES_METHOD** -> uilogging.core.logger.UILoggingCore.isFeatureEnabled (Runtime class dictionary)
- uilogging.core.logger.UILoggingCore - **DECLARES_METHOD** -> uilogging.core.logger.UILoggingCore._startSessionKeeper (Runtime class dictionary)
- uilogging.core.logger.UILoggingCore - **DECLARES_METHOD** -> uilogging.core.logger.UILoggingCore.log (Runtime class dictionary)
- uilogging.core.logger.UILoggingCore - **DECLARES_METHOD** -> uilogging.core.logger.UILoggingCore._shutdown (Runtime class dictionary)
- uilogging.core.logger.UILoggingCore - **DECLARES_METHOD** -> uilogging.core.logger.UILoggingCore.send (Runtime class dictionary)
- uilogging.core.logger.UILoggingCore - **DECLARES_METHOD** -> uilogging.core.logger.UILoggingCore.start (Runtime class dictionary)
- uilogging.core.logger.UILoggingCore - **DECLARES_METHOD** -> uilogging.core.logger.UILoggingCore.init (Runtime class dictionary)
- uilogging.core.logger.UILoggingCore - **DECLARES_PROPERTY** -> uilogging.core.logger.UILoggingCore._disabled (Runtime property descriptor)
- uilogging.core.logger.UILoggingCore - **DECLARES_METHOD** -> uilogging.core.logger.UILoggingCore.logImmediately (Runtime class dictionary)