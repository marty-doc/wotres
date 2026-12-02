# gui.lobby_context

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.lobby_context
- **Objects:** 322
- **Updated:** 2026-12-02 11:14:25

## Objects

### gui.lobby_context

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/lobby_context.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "BigWorld", 
    "CURRENT_REALM", 
    "EventManager", 
    "IConnectionManager", 
    "IItemsCache", 
    "ILobbyContext", 
    "Int32IDGenerator", 
    "LOG_ERROR", 
    "LOG_NOTE", 
    "LobbyContext", 
    "LobbyContextChangeListener", 
    "MISC_GUI_SETTINGS", 
    "SafeEvent", 
    "ServerSettings", 
    "_switchAudioState", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "dependency", 
    "g_preDefinedHosts", 
    "isRoamingEnabled", 
    "setSpatialAudioEnabled", 
    "viewitems"
  ]
}

**Additional Topics:** User Interface, Localization and Text

### gui.lobby_context.CURRENT_REALM

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

EU

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Localization and Text

### gui.lobby_context.EventManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.lobby_context.EventManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.EventManager"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.lobby_context.EventManager.hasAnyListener

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.EventManager"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.lobby_context.EventManager.register

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.EventManager"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.lobby_context.IConnectionManager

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

**Additional Topics:** User Interface, Localization and Text, Networking and Protocols

### gui.lobby_context.IConnectionManager.areaID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.IConnectionManager"
}

**Additional Topics:** User Interface, Localization and Text, Networking and Protocols

### gui.lobby_context.IConnectionManager.availableHosts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.IConnectionManager"
}

**Additional Topics:** User Interface, Localization and Text, Networking and Protocols

### gui.lobby_context.IConnectionManager.checkClientServerVersions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientVersion, serverVersion)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Networking and Protocols

### gui.lobby_context.IConnectionManager.connectionMethod

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.IConnectionManager"
}

**Additional Topics:** User Interface, Localization and Text, Networking and Protocols

### gui.lobby_context.IConnectionManager.databaseID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.IConnectionManager"
}

**Additional Topics:** User Interface, Localization and Text, Networking and Protocols

### gui.lobby_context.IConnectionManager.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.IConnectionManager"
}

**Additional Topics:** User Interface, Localization and Text, Networking and Protocols

### gui.lobby_context.IConnectionManager.initiateConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, password, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.IConnectionManager"
}

**Additional Topics:** User Interface, Localization and Text, Networking and Protocols

### gui.lobby_context.IConnectionManager.isAvailablePeriphery

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.IConnectionManager"
}

**Additional Topics:** User Interface, Localization and Text, Networking and Protocols

### gui.lobby_context.IConnectionManager.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.IConnectionManager"
}

**Additional Topics:** User Interface, Localization and Text, Networking and Protocols

### gui.lobby_context.IConnectionManager.isDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.IConnectionManager"
}

**Additional Topics:** User Interface, Localization and Text, Networking and Protocols

### gui.lobby_context.IConnectionManager.isStandalone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.IConnectionManager"
}

**Additional Topics:** User Interface, Localization and Text, Networking and Protocols

### gui.lobby_context.IConnectionManager.lastLoginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.IConnectionManager"
}

**Additional Topics:** User Interface, Localization and Text, Networking and Protocols

### gui.lobby_context.IConnectionManager.loginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.IConnectionManager"
}

**Additional Topics:** User Interface, Localization and Text, Networking and Protocols

### gui.lobby_context.IConnectionManager.peripheryID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.IConnectionManager"
}

**Additional Topics:** User Interface, Localization and Text, Networking and Protocols

### gui.lobby_context.IConnectionManager.peripheryRoutingGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.IConnectionManager"
}

**Additional Topics:** User Interface, Localization and Text, Networking and Protocols

### gui.lobby_context.IConnectionManager.serverUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Networking and Protocols

### gui.lobby_context.IConnectionManager.serverUserNameShort

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Networking and Protocols

### gui.lobby_context.IConnectionManager.setKickedFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Networking and Protocols

### gui.lobby_context.IConnectionManager.setLastLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, email)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.IConnectionManager"
}

**Additional Topics:** User Interface, Localization and Text, Networking and Protocols

### gui.lobby_context.IConnectionManager.setPeripheryRoutingGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routingGroup, availableHosts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.IConnectionManager"
}

**Additional Topics:** User Interface, Localization and Text, Networking and Protocols

### gui.lobby_context.IConnectionManager.stopRetryConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.IConnectionManager"
}

**Additional Topics:** User Interface, Localization and Text, Networking and Protocols

### gui.lobby_context.IConnectionManager.url

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.IConnectionManager"
}

**Additional Topics:** User Interface, Localization and Text, Networking and Protocols

### gui.lobby_context.IItemsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** User Interface, Localization and Text

### gui.lobby_context.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.IItemsCache"
}

**Additional Topics:** User Interface, Localization and Text, Vehicles

### gui.lobby_context.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.IItemsCache"
}

**Additional Topics:** User Interface, Localization and Text

### gui.lobby_context.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.IItemsCache"
}

**Additional Topics:** User Interface, Localization and Text

### gui.lobby_context.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.IItemsCache"
}

**Additional Topics:** User Interface, Localization and Text

### gui.lobby_context.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.IItemsCache"
}

**Additional Topics:** User Interface, Localization and Text

### gui.lobby_context.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.IItemsCache"
}

**Additional Topics:** User Interface, Localization and Text

### gui.lobby_context.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ILobbyContext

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

**Additional Topics:** User Interface, Localization and Text

### gui.lobby_context.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.lobby_context.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.lobby_context.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.lobby_context.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.lobby_context.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.lobby_context.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.lobby_context.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.lobby_context.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.lobby_context.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.lobby_context.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, User Interface, Localization and Text

### gui.lobby_context.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.lobby_context.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.lobby_context.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.lobby_context.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.lobby_context.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.lobby_context.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.lobby_context.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.lobby_context.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.lobby_context.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.lobby_context.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.lobby_context.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.lobby_context.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.lobby_context.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ILobbyContext"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.lobby_context.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.lobby_context.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.lobby_context.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.lobby_context.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.lobby_context.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.lobby_context.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.lobby_context.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.lobby_context.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.lobby_context.Int32IDGenerator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "currSequenceID", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Localization and Text

### gui.lobby_context.Int32IDGenerator.currSequenceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.Int32IDGenerator"
}

**Additional Topics:** User Interface, Localization and Text

### gui.lobby_context.Int32IDGenerator.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.Int32IDGenerator"
}

**Additional Topics:** User Interface, Localization and Text

### gui.lobby_context.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Localization and Text

### gui.lobby_context.LOG_NOTE

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Localization and Text

### gui.lobby_context.LobbyContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "_LobbyContext__notifyToUpdate", 
    "_isSkipPeripheryChecking", 
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "connectionMgr", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getEpicBattlesCount", 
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
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "skeletons.gui.lobby_context.ILobbyContext"
  ]
}

**Additional Topics:** User Interface, Localization and Text

### gui.lobby_context.LobbyContext._LobbyContext__notifyToUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.LobbyContext"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.lobby_context.LobbyContext._isSkipPeripheryChecking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.LobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.lobby_context.LobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.LobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.lobby_context.LobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.LobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.lobby_context.LobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.LobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.lobby_context.LobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.LobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.lobby_context.LobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.LobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.lobby_context.LobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.LobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.lobby_context.LobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.LobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.lobby_context.LobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.LobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.lobby_context.LobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.LobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.LobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.LobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.lobby_context.LobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.LobbyContext"
}

**Additional Topics:** Clans and Team Play, User Interface, Localization and Text

### gui.lobby_context.LobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.LobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.LobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.LobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.lobby_context.LobbyContext.getEpicBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.LobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.lobby_context.LobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.LobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.lobby_context.LobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.LobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.lobby_context.LobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.LobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.lobby_context.LobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.LobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.lobby_context.LobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.LobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.lobby_context.LobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.LobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.lobby_context.LobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.LobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.lobby_context.LobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.LobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.lobby_context.LobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.LobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.lobby_context.LobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.LobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.lobby_context.LobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.LobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.lobby_context.LobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.LobbyContext"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.lobby_context.LobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.LobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.lobby_context.LobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.LobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.lobby_context.LobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.LobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.lobby_context.LobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.LobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.lobby_context.LobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.LobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.lobby_context.LobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.LobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.lobby_context.LobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.LobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.lobby_context.LobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.LobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.lobby_context.LobbyContextChangeListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_LobbyContextChangeListener__notifiers", 
    "_LobbyContextChangeListener__proxy", 
    "addNotifier", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.lobby_context.LobbyContextChangeListener.addNotifier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notifier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.LobbyContextChangeListener"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.lobby_context.LobbyContextChangeListener.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.LobbyContextChangeListener"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.lobby_context.MISC_GUI_SETTINGS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

misc_gui_settings

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Localization and Text, Resources and Configuration, XML and Game Configuration

### gui.lobby_context.SafeEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "Event.Event"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.lobby_context.ServerSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 201, 
  "attribute_names": [
    "_ServerSettings__getGlobalSetting", 
    "_ServerSettings__updateABFeatureTestConfig", 
    "_ServerSettings__updateAdvancedAchievementsConfig", 
    "_ServerSettings__updateBattleMatters", 
    "_ServerSettings__updateBattleRoyale", 
    "_ServerSettings__updateBlueprints", 
    "_ServerSettings__updateBlueprintsConvertSaleConfig", 
    "_ServerSettings__updateClanProfile", 
    "_ServerSettings__updateCollectionsConfig", 
    "_ServerSettings__updateEULA", 
    "_ServerSettings__updateEasyTankEquipConfig", 
    "_ServerSettings__updateEpic", 
    "_ServerSettings__updateEventBattles", 
    "_ServerSettings__updateExchangeRates", 
    "_ServerSettings__updateGiftSystemConfig", 
    "_ServerSettings__updateIngameTournamentConfig", 
    "_ServerSettings__updateLimitedUIConfig", 
    "_ServerSettings__updateLiveOpsWebEventsConfig", 
    "_ServerSettings__updateLootBoxSystemConfig", 
    "_ServerSettings__updateLootBoxesTooltipConfig", 
    "_ServerSettings__updateMapbox", 
    "_ServerSettings__updatePeripheryRoutingConfig", 
    "_ServerSettings__updatePersonalReserves", 
    "_ServerSettings__updatePlayLimitsConfig", 
    "_ServerSettings__updatePreBattleHighlightsConfig", 
    "_ServerSettings__updatePreModerationConfig", 
    "_ServerSettings__updatePrestigeMilestonesConfig", 
    "_ServerSettings__updateProgressiveReward", 
    "_ServerSettings__updateRanked", 
    "_ServerSettings__updateReactiveCommunicationConfig", 
    "_ServerSettings__updateReferralProgramConfig", 
    "_ServerSettings__updateSeniorityAwards", 
    "_ServerSettings__updateShop", 
    "_ServerSettings__updateSquadBonus", 
    "_ServerSettings__updateSteamShadeConfig", 
    "_ServerSettings__updateTournamentsConfig", 
    "_ServerSettings__updateUILogging", 
    "_ServerSettings__updateUnitAssemblerConfig", 
    "_ServerSettings__updateVehiclePostProgressionConfig", 
    "_ServerSettings__updateW2GTConfig", 
    "_ServerSettings__updateWgcg", 
    "_ServerSettings__updateWgnp", 
    "_ServerSettings__updateWinbackConfig", 
    "abFeatureTestConfig", 
    "advancedAchievementsConfig", 
    "battleMattersConfig", 
    "battleRoyale", 
    "blueprintsConfig", 
    "bwHallOfFame", 
    "challengesConfig", 
    "clanProfile", 
    "clear", 
    "collectionsConfig", 
    "eSportCurrentSeason", 
    "elenUpdateInterval", 
    "epicBattles", 
    "epicMetaGame", 
    "eula", 
    "eventBattlesConfig", 
    "exchangeRates", 
    "fileServer", 
    "frontline", 
    "getAchievements20GeneralConfig", 
    "getActiveTestConfirmationConfig", 
    "getAdditionalBonusConfig", 
    "getBattlePassConfig", 
    "getBlueprintsConvertSaleConfig", 
    "getClansConfig", 
    "getConfigModel", 
    "getCrystalRewardConfig", 
    "getCustomizationQuestsConfig", 
    "getDailyQuestConfig", 
    "getDisabledPMOperations", 
    "getDisabledPersonalMissions", 
    "getDogTagsConfig", 
    "getEasyTankEquip", 
    "getHeroVehicles", 
    "getLootBoxConfig", 
    "getLootBoxSystemConfig", 
    "getLootBoxesTooltipConfig", 
    "getMagneticAutoAimConfig", 
    "getMarathonConfig", 
    "getMiscGUISettings", 
    "getOptionalDevicesUsageConfig", 
    "getPetSystemConfig", 
    "getPiggyBankConfig", 
    "getPreferredMapsConfig", 
    "getPremQuestsConfig", 
    "getPremiumCreditsBonus", 
    "getPremiumXPBonus", 
    "getProgressiveRewardConfig", 
    "getRandomBattleLevelsForDemonstrator", 
    "getRandomMapsForDemonstrator", 
    "getReactiveCommunicationConfig", 
    "getSeniorityAwardsConfig", 
    "getSettings", 
    "getSquadRestrictions", 
    "getTradeInConfig", 
    "giftSystemConfig", 
    "ingameTournamentConfig", 
    "isAnonymizerEnabled", 
    "isAutoSellCheckBoxEnabled", 
    "isBattleBoostersEnabled", 
    "isBattleNotifierEnabled", 
    "isBlueprintDataChangedInDiff", 
    "isChatEnabled", 
    "isCollectorVehicleEnabled", 
    "isCommandBattleEnabled", 
    "isCrewBooksPurchaseEnabled", 
    "isCrewBooksSaleEnabled", 
    "isCustomizationEnabled", 
    "isDogTagComponentUnlockingEnabled", 
    "isDogTagCustomizationScreenEnabled", 
    "isDogTagEnabled", 
    "isDogTagInBattleEnabled", 
    "isDogTagInPostBattleEnabled", 
    "isDogTagsBattleMarkerEnabled", 
    "isElenEnabled", 
    "isEpicBattleEnabled", 
    "isEpicRandomAchievementsEnabled", 
    "isEpicRandomEnabled", 
    "isEpicRandomMarkOfMasteryEnabled", 
    "isEpicRandomMarksOnGunEnabled", 
    "isFieldPostEnabled", 
    "isGlobalMapEnabled", 
    "isHangarGeneralChatEnabled", 
    "isHofEnabled", 
    "isJunkCrewConversionEnabled", 
    "isLeaguesEnabled", 
    "isLegacyModeSelectorEnabled", 
    "isLinkWithHoFEnabled", 
    "isLootBoxEnabled", 
    "isLootBoxesEnabled", 
    "isManualEnabled", 
    "isMapsTrainingEnabled", 
    "isMentoringLicenseEnabled", 
    "isNationChangeEnabled", 
    "isOffersEnabled", 
    "isPMBattleProgressEnabled", 
    "isPersonalMissionsEnabled", 
    "isPhysicsSoundEnabled", 
    "isPlayerSubscriptionsEnabled", 
    "isPlayerSubscriptionsEntrypointHidden", 
    "isPreferredMapsEnabled", 
    "isPremiumInPostBattleEnabled", 
    "isPromoLoggingEnabled", 
    "isReferralProgramEnabled", 
    "isSandboxEnabled", 
    "isSessionStatsEnabled", 
    "isShopDataChangedInDiff", 
    "isSkillComponentsEnabled", 
    "isStorageEnabled", 
    "isStrongholdsEnabled", 
    "isTankmanRestoreEnabled", 
    "isTelecomRentalsEnabled", 
    "isTournamentEnabled", 
    "isTrainingBattleEnabled", 
    "isTrophyDevicesEnabled", 
    "isVehicleComparingEnabled", 
    "isVehicleRestoreEnabled", 
    "isWTREnabled", 
    "limitedUIConfig", 
    "liveOpsWebEventsConfig", 
    "lootBoxesTooltipConfig", 
    "mapbox", 
    "pbhConfig", 
    "peripheryRoutingConfig", 
    "personalReservesConfig", 
    "playLimitsConfig", 
    "preModerationConfig", 
    "prestigeConfig", 
    "prestigeMilestonesConfig", 
    "productCatalog", 
    "rankedBattles", 
    "recertificationFormState", 
    "referralProgramConfig", 
    "regionals", 
    "rewardBookId", 
    "roaming", 
    "set", 
    "shop", 
    "spgRedesignFeatures", 
    "squadPremiumBonus", 
    "steamShadeConfig", 
    "stronghold", 
    "telecomConfig", 
    "tournament", 
    "uiLogging", 
    "unitAssemblerConfig", 
    "update", 
    "vehiclePostProgression", 
    "w2gtConfig", 
    "wgcg", 
    "wgnp", 
    "winbackConfig", 
    "xppToConvert"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.lobby_context.ServerSettings._ServerSettings__getGlobalSetting

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.lobby_context.ServerSettings._ServerSettings__updateABFeatureTestConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettingsDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings._ServerSettings__updateAdvancedAchievementsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettingsDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings._ServerSettings__updateBattleMatters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings._ServerSettings__updateBattleRoyale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings._ServerSettings__updateBlueprints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.lobby_context.ServerSettings._ServerSettings__updateBlueprintsConvertSaleConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings._ServerSettings__updateClanProfile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings._ServerSettings__updateCollectionsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings._ServerSettings__updateEULA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.lobby_context.ServerSettings._ServerSettings__updateEasyTankEquipConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettingsDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings._ServerSettings__updateEpic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.lobby_context.ServerSettings._ServerSettings__updateEventBattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Events and Handlers

### gui.lobby_context.ServerSettings._ServerSettings__updateExchangeRates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.lobby_context.ServerSettings._ServerSettings__updateGiftSystemConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettingsDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings._ServerSettings__updateIngameTournamentConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettingsDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Clans and Team Play, Client-Server Communication, User Interface

### gui.lobby_context.ServerSettings._ServerSettings__updateLimitedUIConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettingsDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings._ServerSettings__updateLiveOpsWebEventsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettingsDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, Events and Handlers, User Interface

### gui.lobby_context.ServerSettings._ServerSettings__updateLootBoxSystemConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings._ServerSettings__updateLootBoxesTooltipConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettingsDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings._ServerSettings__updateMapbox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.lobby_context.ServerSettings._ServerSettings__updatePeripheryRoutingConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings._ServerSettings__updatePersonalReserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettingsDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.lobby_context.ServerSettings._ServerSettings__updatePlayLimitsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettingsDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings._ServerSettings__updatePreBattleHighlightsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettingsDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Logic, Client-Server Communication, User Interface

### gui.lobby_context.ServerSettings._ServerSettings__updatePreModerationConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettingsDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Client-Server Communication, User Interface

### gui.lobby_context.ServerSettings._ServerSettings__updatePrestigeMilestonesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettingsDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings._ServerSettings__updateProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Progression and Economy

### gui.lobby_context.ServerSettings._ServerSettings__updateRanked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings._ServerSettings__updateReactiveCommunicationConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings._ServerSettings__updateReferralProgramConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettingsDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings._ServerSettings__updateSeniorityAwards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.lobby_context.ServerSettings._ServerSettings__updateShop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.lobby_context.ServerSettings._ServerSettings__updateSquadBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sourceSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.lobby_context.ServerSettings._ServerSettings__updateSteamShadeConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettingsDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings._ServerSettings__updateTournamentsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Clans and Team Play, Client-Server Communication, User Interface

### gui.lobby_context.ServerSettings._ServerSettings__updateUILogging

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Logging and Diagnostics

### gui.lobby_context.ServerSettings._ServerSettings__updateUnitAssemblerConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings._ServerSettings__updateVehiclePostProgressionConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettingsDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings._ServerSettings__updateW2GTConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettingsDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings._ServerSettings__updateWgcg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.lobby_context.ServerSettings._ServerSettings__updateWgnp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.lobby_context.ServerSettings._ServerSettings__updateWinbackConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings.abFeatureTestConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings.advancedAchievementsConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings.battleMattersConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Logic, Client-Server Communication, User Interface

### gui.lobby_context.ServerSettings.battleRoyale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings.blueprintsConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings.bwHallOfFame

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.lobby_context.ServerSettings.challengesConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings.clanProfile

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.lobby_context.ServerSettings.collectionsConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings.eSportCurrentSeason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.lobby_context.ServerSettings.elenUpdateInterval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.lobby_context.ServerSettings.epicBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings.epicMetaGame

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.lobby_context.ServerSettings.eula

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.lobby_context.ServerSettings.eventBattlesConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Logic, Battle Modes and Scenarios, Client-Server Communication

### gui.lobby_context.ServerSettings.exchangeRates

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.lobby_context.ServerSettings.fileServer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.lobby_context.ServerSettings.frontline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.lobby_context.ServerSettings.getAchievements20GeneralConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings.getActiveTestConfirmationConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings.getAdditionalBonusConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings.getBattlePassConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Logic, Client-Server Communication, User Interface

### gui.lobby_context.ServerSettings.getBlueprintsConvertSaleConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings.getClansConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Clans and Team Play, Client-Server Communication, User Interface

### gui.lobby_context.ServerSettings.getConfigModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, schema)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Client-Server Communication, User Interface

### gui.lobby_context.ServerSettings.getCrystalRewardConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings.getCustomizationQuestsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, Vehicle Customization, User Interface

### gui.lobby_context.ServerSettings.getDailyQuestConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings.getDisabledPMOperations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Missions and Objectives

### gui.lobby_context.ServerSettings.getDisabledPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Missions and Objectives, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings.getDogTagsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings.getEasyTankEquip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.lobby_context.ServerSettings.getHeroVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.lobby_context.ServerSettings.getLootBoxConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings.getLootBoxSystemConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings.getLootBoxesTooltipConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings.getMagneticAutoAimConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings.getMarathonConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings.getMiscGUISettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.lobby_context.ServerSettings.getOptionalDevicesUsageConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Resources and Configuration

### gui.lobby_context.ServerSettings.getPetSystemConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings.getPiggyBankConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings.getPreferredMapsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings.getPremQuestsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings.getPremiumCreditsBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Progression and Economy

### gui.lobby_context.ServerSettings.getPremiumXPBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.lobby_context.ServerSettings.getProgressiveRewardConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings.getRandomBattleLevelsForDemonstrator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings.getRandomMapsForDemonstrator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.lobby_context.ServerSettings.getReactiveCommunicationConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings.getSeniorityAwardsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.lobby_context.ServerSettings.getSquadRestrictions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.lobby_context.ServerSettings.getTradeInConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings.giftSystemConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings.ingameTournamentConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Clans and Team Play, Client-Server Communication, User Interface

### gui.lobby_context.ServerSettings.isAnonymizerEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.lobby_context.ServerSettings.isAutoSellCheckBoxEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.lobby_context.ServerSettings.isBattleBoostersEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

### gui.lobby_context.ServerSettings.isBattleNotifierEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings.isBlueprintDataChangedInDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.lobby_context.ServerSettings.isChatEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.lobby_context.ServerSettings.isCollectorVehicleEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.lobby_context.ServerSettings.isCommandBattleEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings.isCrewBooksPurchaseEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, User Interface, Localization and Text

### gui.lobby_context.ServerSettings.isCrewBooksSaleEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, User Interface, Localization and Text

### gui.lobby_context.ServerSettings.isCustomizationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Vehicle Customization, User Interface, Hangar and Garage

### gui.lobby_context.ServerSettings.isDogTagComponentUnlockingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** User Interface, Client-Server Communication, Entities and Components, Localization and Text

### gui.lobby_context.ServerSettings.isDogTagCustomizationScreenEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** User Interface, Client-Server Communication, Vehicle Customization, Hangar and Garage

### gui.lobby_context.ServerSettings.isDogTagEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.lobby_context.ServerSettings.isDogTagInBattleEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings.isDogTagInPostBattleEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings.isDogTagsBattleMarkerEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Battle Interface and HUD

### gui.lobby_context.ServerSettings.isElenEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.lobby_context.ServerSettings.isEpicBattleEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings.isEpicRandomAchievementsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Progression and Economy

### gui.lobby_context.ServerSettings.isEpicRandomEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.lobby_context.ServerSettings.isEpicRandomMarkOfMasteryEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.lobby_context.ServerSettings.isEpicRandomMarksOnGunEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.lobby_context.ServerSettings.isFieldPostEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.lobby_context.ServerSettings.isGlobalMapEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.lobby_context.ServerSettings.isHangarGeneralChatEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage, Localization and Text

### gui.lobby_context.ServerSettings.isHofEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.lobby_context.ServerSettings.isJunkCrewConversionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, User Interface, Localization and Text

### gui.lobby_context.ServerSettings.isLeaguesEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.lobby_context.ServerSettings.isLegacyModeSelectorEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings.isLinkWithHoFEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.lobby_context.ServerSettings.isLootBoxEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.lobby_context.ServerSettings.isLootBoxesEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.lobby_context.ServerSettings.isManualEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.lobby_context.ServerSettings.isMapsTrainingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings.isMentoringLicenseEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.lobby_context.ServerSettings.isNationChangeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.lobby_context.ServerSettings.isOffersEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.lobby_context.ServerSettings.isPMBattleProgressEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings.isPersonalMissionsEnabled

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Missions and Objectives, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings.isPhysicsSoundEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Sound and Audio, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings.isPlayerSubscriptionsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.lobby_context.ServerSettings.isPlayerSubscriptionsEntrypointHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.lobby_context.ServerSettings.isPreferredMapsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.lobby_context.ServerSettings.isPremiumInPostBattleEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings.isPromoLoggingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Logging and Diagnostics

### gui.lobby_context.ServerSettings.isReferralProgramEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.lobby_context.ServerSettings.isSandboxEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.lobby_context.ServerSettings.isSessionStatsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.lobby_context.ServerSettings.isShopDataChangedInDiff

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.lobby_context.ServerSettings.isSkillComponentsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** User Interface, Client-Server Communication, Crew and Skills, Entities and Components

### gui.lobby_context.ServerSettings.isStorageEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.lobby_context.ServerSettings.isStrongholdsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings.isTankmanRestoreEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.lobby_context.ServerSettings.isTelecomRentalsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.lobby_context.ServerSettings.isTournamentEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings.isTrainingBattleEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, User Interface

### gui.lobby_context.ServerSettings.isTrophyDevicesEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.lobby_context.ServerSettings.isVehicleComparingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.lobby_context.ServerSettings.isVehicleRestoreEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.lobby_context.ServerSettings.isWTREnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.lobby_context.ServerSettings.limitedUIConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings.liveOpsWebEventsConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, Events and Handlers, User Interface

### gui.lobby_context.ServerSettings.lootBoxesTooltipConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings.mapbox

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.lobby_context.ServerSettings.pbhConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings.peripheryRoutingConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings.personalReservesConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings.playLimitsConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings.preModerationConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Client-Server Communication, User Interface

### gui.lobby_context.ServerSettings.prestigeConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings.prestigeMilestonesConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings.productCatalog

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.lobby_context.ServerSettings.rankedBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, User Interface

### gui.lobby_context.ServerSettings.recertificationFormState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.lobby_context.ServerSettings.referralProgramConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings.regionals

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.lobby_context.ServerSettings.rewardBookId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Progression and Economy

### gui.lobby_context.ServerSettings.roaming

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.lobby_context.ServerSettings.set

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.lobby_context.ServerSettings.shop

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.lobby_context.ServerSettings.spgRedesignFeatures

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.lobby_context.ServerSettings.squadPremiumBonus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.lobby_context.ServerSettings.steamShadeConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings.stronghold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings.telecomConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings.tournament

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings.uiLogging

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Logging and Diagnostics

### gui.lobby_context.ServerSettings.unitAssemblerConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettingsDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.lobby_context.ServerSettings.vehiclePostProgression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Progression and Economy

### gui.lobby_context.ServerSettings.w2gtConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings.wgcg

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.lobby_context.ServerSettings.wgnp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.lobby_context.ServerSettings.winbackConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.ServerSettings.xppToConvert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.lobby_context.ServerSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.lobby_context._switchAudioState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (miscGuiSettings)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, User Interface, Localization and Text

### gui.lobby_context.adisp_async

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text

### gui.lobby_context.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Localization and Text, Platform and System Integration

### gui.lobby_context.g_preDefinedHosts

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

**Additional Topics:** User Interface, Localization and Text

### gui.lobby_context.isRoamingEnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (attrs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Localization and Text

### gui.lobby_context.setSpatialAudioEnabled

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

setSpatialAudioEnabled(arg0: bool) -> None

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, User Interface, Localization and Text

### gui.lobby_context.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Localization and Text

## Relationships

- gui.lobby_context - **EXPOSES_RUNTIME_INSTANCE** -> predefined_hosts._PreDefinedHostList (Instance found in module global namespace)
- gui.lobby_context.LobbyContext - **INHERITS** -> skeletons.gui.lobby_context.ILobbyContext (Runtime class __bases__)
- gui.lobby_context.LobbyContext - **DECLARES_METHOD** -> gui.lobby_context.LobbyContext.getCredentials (Runtime class dictionary)
- gui.lobby_context.LobbyContext - **DECLARES_METHOD** -> gui.lobby_context.LobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.lobby_context.LobbyContext - **DECLARES_METHOD** -> gui.lobby_context.LobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.lobby_context.LobbyContext - **DECLARES_METHOD** -> gui.lobby_context.LobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.lobby_context.LobbyContext - **DECLARES_METHOD** -> gui.lobby_context.LobbyContext.getRegionCode (Runtime class dictionary)
- gui.lobby_context.LobbyContext - **DECLARES_METHOD** -> gui.lobby_context.LobbyContext.getServerSettings (Runtime class dictionary)
- gui.lobby_context.LobbyContext - **DECLARES_PROPERTY** -> gui.lobby_context.LobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.lobby_context.LobbyContext - **DECLARES_METHOD** -> gui.lobby_context.LobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.lobby_context.LobbyContext - **DECLARES_METHOD** -> gui.lobby_context.LobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.lobby_context.LobbyContext - **DECLARES_METHOD** -> gui.lobby_context.LobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.lobby_context.LobbyContext - **DECLARES_METHOD** -> gui.lobby_context.LobbyContext._LobbyContext__notifyToUpdate (Runtime class dictionary)
- gui.lobby_context.LobbyContext - **DECLARES_METHOD** -> gui.lobby_context.LobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.lobby_context.LobbyContext - **DECLARES_METHOD** -> gui.lobby_context.LobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.lobby_context.LobbyContext - **DECLARES_METHOD** -> gui.lobby_context.LobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.lobby_context.LobbyContext - **DECLARES_METHOD** -> gui.lobby_context.LobbyContext.getEpicBattlesCount (Runtime class dictionary)
- gui.lobby_context.LobbyContext - **DECLARES_METHOD** -> gui.lobby_context.LobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.lobby_context.LobbyContext - **DECLARES_METHOD** -> gui.lobby_context.LobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.lobby_context.LobbyContext - **DECLARES_METHOD** -> gui.lobby_context.LobbyContext.isAccountComplete (Runtime class dictionary)
- gui.lobby_context.LobbyContext - **DECLARES_METHOD** -> gui.lobby_context.LobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.lobby_context.LobbyContext - **DECLARES_METHOD** -> gui.lobby_context.LobbyContext.getPeripheryName (Runtime class dictionary)
- gui.lobby_context.LobbyContext - **DECLARES_METHOD** -> gui.lobby_context.LobbyContext.setCredentials (Runtime class dictionary)
- gui.lobby_context.LobbyContext - **DECLARES_METHOD** -> gui.lobby_context.LobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.lobby_context.LobbyContext - **DECLARES_METHOD** -> gui.lobby_context.LobbyContext.update (Runtime class dictionary)
- gui.lobby_context.LobbyContext - **DECLARES_METHOD** -> gui.lobby_context.LobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.lobby_context.LobbyContext - **DECLARES_METHOD** -> gui.lobby_context.LobbyContext._isSkipPeripheryChecking (Runtime class dictionary)
- gui.lobby_context.LobbyContext - **DECLARES_METHOD** -> gui.lobby_context.LobbyContext.setServerSettings (Runtime class dictionary)
- gui.lobby_context.LobbyContext - **DECLARES_METHOD** -> gui.lobby_context.LobbyContext.setAccountComplete (Runtime class dictionary)
- gui.lobby_context.LobbyContext - **DECLARES_METHOD** -> gui.lobby_context.LobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.lobby_context.LobbyContext - **DECLARES_METHOD** -> gui.lobby_context.LobbyContext.getBattlesCount (Runtime class dictionary)
- gui.lobby_context.LobbyContext - **DECLARES_METHOD** -> gui.lobby_context.LobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.lobby_context.LobbyContext - **DECLARES_METHOD** -> gui.lobby_context.LobbyContext.clear (Runtime class dictionary)
- gui.lobby_context.LobbyContext - **DECLARES_METHOD** -> gui.lobby_context.LobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.lobby_context.LobbyContext - **DECLARES_METHOD** -> gui.lobby_context.LobbyContext.getGuiCtx (Runtime class dictionary)
- gui.lobby_context.LobbyContext - **DECLARES_METHOD** -> gui.lobby_context.LobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.lobby_context.LobbyContext - **DECLARES_PROPERTY** -> gui.lobby_context.LobbyContext.collectUiStats (Runtime property descriptor)
- gui.lobby_context.LobbyContext - **DECLARES_METHOD** -> gui.lobby_context.LobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.lobby_context.ServerSettings - **DECLARES_PROPERTY** -> gui.lobby_context.ServerSettings.shop (Runtime property descriptor)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.isPlayerSubscriptionsEntrypointHidden (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.getConfigModel (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_PROPERTY** -> gui.lobby_context.ServerSettings.epicBattles (Runtime property descriptor)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.isReferralProgramEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings._ServerSettings__updateReactiveCommunicationConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.isLootBoxEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_PROPERTY** -> gui.lobby_context.ServerSettings.bwHallOfFame (Runtime property descriptor)
- gui.lobby_context.ServerSettings - **DECLARES_PROPERTY** -> gui.lobby_context.ServerSettings.lootBoxesTooltipConfig (Runtime property descriptor)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.getBattlePassConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_PROPERTY** -> gui.lobby_context.ServerSettings.battleMattersConfig (Runtime property descriptor)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.getDisabledPersonalMissions (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.isAnonymizerEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_PROPERTY** -> gui.lobby_context.ServerSettings.personalReservesConfig (Runtime property descriptor)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings._ServerSettings__updateCollectionsConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.isOffersEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.getPetSystemConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_PROPERTY** -> gui.lobby_context.ServerSettings.regionals (Runtime property descriptor)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.isVehicleComparingEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.isPremiumInPostBattleEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.isHofEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings._ServerSettings__updateEventBattles (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings._ServerSettings__updateVehiclePostProgressionConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_PROPERTY** -> gui.lobby_context.ServerSettings.liveOpsWebEventsConfig (Runtime property descriptor)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.isBattleBoostersEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_PROPERTY** -> gui.lobby_context.ServerSettings.clanProfile (Runtime property descriptor)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings._ServerSettings__updateLiveOpsWebEventsConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.isAutoSellCheckBoxEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings._ServerSettings__updateAdvancedAchievementsConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.isMapsTrainingEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.getSeniorityAwardsConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_PROPERTY** -> gui.lobby_context.ServerSettings.prestigeMilestonesConfig (Runtime property descriptor)
- gui.lobby_context.ServerSettings - **DECLARES_PROPERTY** -> gui.lobby_context.ServerSettings.epicMetaGame (Runtime property descriptor)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings._ServerSettings__updateExchangeRates (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.isSkillComponentsEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_PROPERTY** -> gui.lobby_context.ServerSettings.blueprintsConfig (Runtime property descriptor)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.isTournamentEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_PROPERTY** -> gui.lobby_context.ServerSettings.giftSystemConfig (Runtime property descriptor)
- gui.lobby_context.ServerSettings - **DECLARES_PROPERTY** -> gui.lobby_context.ServerSettings.winbackConfig (Runtime property descriptor)
- gui.lobby_context.ServerSettings - **DECLARES_PROPERTY** -> gui.lobby_context.ServerSettings.preModerationConfig (Runtime property descriptor)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings._ServerSettings__updateTournamentsConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings._ServerSettings__updateBlueprintsConvertSaleConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.isPlayerSubscriptionsEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_PROPERTY** -> gui.lobby_context.ServerSettings.abFeatureTestConfig (Runtime property descriptor)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.getAdditionalBonusConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings._ServerSettings__updateWgcg (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.isLeaguesEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings._ServerSettings__updateEULA (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_PROPERTY** -> gui.lobby_context.ServerSettings.eula (Runtime property descriptor)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings._ServerSettings__updatePlayLimitsConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings._ServerSettings__updateMapbox (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_PROPERTY** -> gui.lobby_context.ServerSettings.peripheryRoutingConfig (Runtime property descriptor)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings._ServerSettings__updateABFeatureTestConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_PROPERTY** -> gui.lobby_context.ServerSettings.steamShadeConfig (Runtime property descriptor)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.isDogTagInBattleEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings._ServerSettings__updateLimitedUIConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.isFieldPostEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_PROPERTY** -> gui.lobby_context.ServerSettings.challengesConfig (Runtime property descriptor)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.isCommandBattleEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings._ServerSettings__updateW2GTConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_PROPERTY** -> gui.lobby_context.ServerSettings.frontline (Runtime property descriptor)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.isPMBattleProgressEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_PROPERTY** -> gui.lobby_context.ServerSettings.battleRoyale (Runtime property descriptor)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.isDogTagCustomizationScreenEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.isSandboxEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.isStorageEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_PROPERTY** -> gui.lobby_context.ServerSettings.exchangeRates (Runtime property descriptor)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.isEpicBattleEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings._ServerSettings__getGlobalSetting (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings._ServerSettings__updateBattleMatters (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings._ServerSettings__updateShop (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.isGlobalMapEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings._ServerSettings__updatePreModerationConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.recertificationFormState (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.getCustomizationQuestsConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.getMarathonConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.update (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.xppToConvert (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_PROPERTY** -> gui.lobby_context.ServerSettings.pbhConfig (Runtime property descriptor)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings._ServerSettings__updateLootBoxesTooltipConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_PROPERTY** -> gui.lobby_context.ServerSettings.vehiclePostProgression (Runtime property descriptor)
- gui.lobby_context.ServerSettings - **DECLARES_PROPERTY** -> gui.lobby_context.ServerSettings.roaming (Runtime property descriptor)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.getAchievements20GeneralConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.getCrystalRewardConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_PROPERTY** -> gui.lobby_context.ServerSettings.playLimitsConfig (Runtime property descriptor)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.isLinkWithHoFEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.isPersonalMissionsEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_PROPERTY** -> gui.lobby_context.ServerSettings.limitedUIConfig (Runtime property descriptor)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.getPreferredMapsConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.isElenEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_PROPERTY** -> gui.lobby_context.ServerSettings.spgRedesignFeatures (Runtime property descriptor)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.getDisabledPMOperations (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.isTankmanRestoreEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.getRandomMapsForDemonstrator (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings._ServerSettings__updatePersonalReserves (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_PROPERTY** -> gui.lobby_context.ServerSettings.referralProgramConfig (Runtime property descriptor)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings._ServerSettings__updateEpic (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_PROPERTY** -> gui.lobby_context.ServerSettings.ingameTournamentConfig (Runtime property descriptor)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.isTelecomRentalsEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.isVehicleRestoreEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.isWTREnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings._ServerSettings__updateBlueprints (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_PROPERTY** -> gui.lobby_context.ServerSettings.uiLogging (Runtime property descriptor)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.set (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings._ServerSettings__updateProgressiveReward (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.getPremiumXPBonus (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.isEpicRandomAchievementsEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.isSessionStatsEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_PROPERTY** -> gui.lobby_context.ServerSettings.w2gtConfig (Runtime property descriptor)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.getTradeInConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.getDogTagsConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.getPremQuestsConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.isLegacyModeSelectorEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_PROPERTY** -> gui.lobby_context.ServerSettings.advancedAchievementsConfig (Runtime property descriptor)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.isPromoLoggingEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.getSquadRestrictions (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.getOptionalDevicesUsageConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.isShopDataChangedInDiff (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.getDailyQuestConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_PROPERTY** -> gui.lobby_context.ServerSettings.mapbox (Runtime property descriptor)
- gui.lobby_context.ServerSettings - **DECLARES_PROPERTY** -> gui.lobby_context.ServerSettings.telecomConfig (Runtime property descriptor)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.isHangarGeneralChatEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings._ServerSettings__updateUILogging (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.isDogTagInPostBattleEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.getLootBoxesTooltipConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_PROPERTY** -> gui.lobby_context.ServerSettings.wgcg (Runtime property descriptor)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.getPremiumCreditsBonus (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_PROPERTY** -> gui.lobby_context.ServerSettings.productCatalog (Runtime property descriptor)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.isMentoringLicenseEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.getClansConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.isManualEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.isDogTagComponentUnlockingEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.isStrongholdsEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.getPiggyBankConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.isJunkCrewConversionEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.elenUpdateInterval (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.isTrainingBattleEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.getMiscGUISettings (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.getLootBoxSystemConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.isDogTagEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings._ServerSettings__updatePeripheryRoutingConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.rewardBookId (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings._ServerSettings__updateSteamShadeConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_PROPERTY** -> gui.lobby_context.ServerSettings.tournament (Runtime property descriptor)
- gui.lobby_context.ServerSettings - **DECLARES_PROPERTY** -> gui.lobby_context.ServerSettings.wgnp (Runtime property descriptor)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings._ServerSettings__updateReferralProgramConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.isCustomizationEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings._ServerSettings__updateIngameTournamentConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.isCrewBooksSaleEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_PROPERTY** -> gui.lobby_context.ServerSettings.eventBattlesConfig (Runtime property descriptor)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.getLootBoxConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings._ServerSettings__updateGiftSystemConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.isBlueprintDataChangedInDiff (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.isBattleNotifierEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings._ServerSettings__updatePreBattleHighlightsConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.getEasyTankEquip (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.getReactiveCommunicationConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.getActiveTestConfirmationConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.getProgressiveRewardConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings._ServerSettings__updateRanked (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings._ServerSettings__updateWinbackConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.getRandomBattleLevelsForDemonstrator (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_PROPERTY** -> gui.lobby_context.ServerSettings.rankedBattles (Runtime property descriptor)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.isTrophyDevicesEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.isEpicRandomEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_PROPERTY** -> gui.lobby_context.ServerSettings.prestigeConfig (Runtime property descriptor)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings._ServerSettings__updateUnitAssemblerConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings._ServerSettings__updatePrestigeMilestonesConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings._ServerSettings__updateSquadBonus (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.getBlueprintsConvertSaleConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings._ServerSettings__updateLootBoxSystemConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.isCrewBooksPurchaseEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.getMagneticAutoAimConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.isCollectorVehicleEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_PROPERTY** -> gui.lobby_context.ServerSettings.eSportCurrentSeason (Runtime property descriptor)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings._ServerSettings__updateClanProfile (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings._ServerSettings__updateEasyTankEquipConfig (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings._ServerSettings__updateWgnp (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.getSettings (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_PROPERTY** -> gui.lobby_context.ServerSettings.squadPremiumBonus (Runtime property descriptor)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.getHeroVehicles (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.isChatEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.isDogTagsBattleMarkerEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.isPhysicsSoundEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_PROPERTY** -> gui.lobby_context.ServerSettings.stronghold (Runtime property descriptor)
- gui.lobby_context.ServerSettings - **DECLARES_PROPERTY** -> gui.lobby_context.ServerSettings.fileServer (Runtime property descriptor)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.isNationChangeEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.isEpicRandomMarkOfMasteryEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.isLootBoxesEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings._ServerSettings__updateSeniorityAwards (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.clear (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings._ServerSettings__updateBattleRoyale (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.isPreferredMapsEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_PROPERTY** -> gui.lobby_context.ServerSettings.unitAssemblerConfig (Runtime property descriptor)
- gui.lobby_context.ServerSettings - **DECLARES_METHOD** -> gui.lobby_context.ServerSettings.isEpicRandomMarksOnGunEnabled (Runtime class dictionary)
- gui.lobby_context.ServerSettings - **DECLARES_PROPERTY** -> gui.lobby_context.ServerSettings.collectionsConfig (Runtime property descriptor)
- gui.lobby_context.SafeEvent - **INHERITS** -> Event.Event (Runtime class __bases__)
- gui.lobby_context.IConnectionManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.lobby_context.IConnectionManager - **DECLARES_METHOD** -> gui.lobby_context.IConnectionManager.initiateConnection (Runtime class dictionary)
- gui.lobby_context.IConnectionManager - **DECLARES_METHOD** -> gui.lobby_context.IConnectionManager.isConnected (Runtime class dictionary)
- gui.lobby_context.IConnectionManager - **DECLARES_PROPERTY** -> gui.lobby_context.IConnectionManager.serverUserName (Runtime property descriptor)
- gui.lobby_context.IConnectionManager - **DECLARES_METHOD** -> gui.lobby_context.IConnectionManager.setLastLogin (Runtime class dictionary)
- gui.lobby_context.IConnectionManager - **DECLARES_PROPERTY** -> gui.lobby_context.IConnectionManager.connectionMethod (Runtime property descriptor)
- gui.lobby_context.IConnectionManager - **DECLARES_METHOD** -> gui.lobby_context.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- gui.lobby_context.IConnectionManager - **DECLARES_PROPERTY** -> gui.lobby_context.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- gui.lobby_context.IConnectionManager - **DECLARES_PROPERTY** -> gui.lobby_context.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- gui.lobby_context.IConnectionManager - **DECLARES_METHOD** -> gui.lobby_context.IConnectionManager.isDisconnected (Runtime class dictionary)
- gui.lobby_context.IConnectionManager - **DECLARES_PROPERTY** -> gui.lobby_context.IConnectionManager.areaID (Runtime property descriptor)
- gui.lobby_context.IConnectionManager - **DECLARES_PROPERTY** -> gui.lobby_context.IConnectionManager.loginName (Runtime property descriptor)
- gui.lobby_context.IConnectionManager - **DECLARES_METHOD** -> gui.lobby_context.IConnectionManager.disconnect (Runtime class dictionary)
- gui.lobby_context.IConnectionManager - **DECLARES_METHOD** -> gui.lobby_context.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- gui.lobby_context.IConnectionManager - **DECLARES_PROPERTY** -> gui.lobby_context.IConnectionManager.url (Runtime property descriptor)
- gui.lobby_context.IConnectionManager - **DECLARES_METHOD** -> gui.lobby_context.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- gui.lobby_context.IConnectionManager - **DECLARES_PROPERTY** -> gui.lobby_context.IConnectionManager.lastLoginName (Runtime property descriptor)
- gui.lobby_context.IConnectionManager - **DECLARES_PROPERTY** -> gui.lobby_context.IConnectionManager.availableHosts (Runtime property descriptor)
- gui.lobby_context.IConnectionManager - **DECLARES_METHOD** -> gui.lobby_context.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- gui.lobby_context.IConnectionManager - **DECLARES_PROPERTY** -> gui.lobby_context.IConnectionManager.databaseID (Runtime property descriptor)
- gui.lobby_context.IConnectionManager - **DECLARES_METHOD** -> gui.lobby_context.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- gui.lobby_context.IConnectionManager - **DECLARES_PROPERTY** -> gui.lobby_context.IConnectionManager.peripheryID (Runtime property descriptor)
- gui.lobby_context.IConnectionManager - **DECLARES_METHOD** -> gui.lobby_context.IConnectionManager.isStandalone (Runtime class dictionary)
- gui.lobby_context.LobbyContextChangeListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.lobby_context.LobbyContextChangeListener - **DECLARES_METHOD** -> gui.lobby_context.LobbyContextChangeListener.addNotifier (Runtime class dictionary)
- gui.lobby_context.LobbyContextChangeListener - **DECLARES_METHOD** -> gui.lobby_context.LobbyContextChangeListener.update (Runtime class dictionary)
- gui.lobby_context.Int32IDGenerator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.lobby_context.Int32IDGenerator - **DECLARES_PROPERTY** -> gui.lobby_context.Int32IDGenerator.currSequenceID (Runtime property descriptor)
- gui.lobby_context.Int32IDGenerator - **DECLARES_METHOD** -> gui.lobby_context.Int32IDGenerator.next (Runtime class dictionary)
- gui.lobby_context.EventManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.lobby_context.EventManager - **DECLARES_PROPERTY** -> gui.lobby_context.EventManager.hasAnyListener (Runtime property descriptor)
- gui.lobby_context.EventManager - **DECLARES_METHOD** -> gui.lobby_context.EventManager.clear (Runtime class dictionary)
- gui.lobby_context.EventManager - **DECLARES_METHOD** -> gui.lobby_context.EventManager.register (Runtime class dictionary)
- gui.lobby_context - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.lobby_context.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.lobby_context.IItemsCache - **DECLARES_PROPERTY** -> gui.lobby_context.IItemsCache.waitForSync (Runtime property descriptor)
- gui.lobby_context.IItemsCache - **DECLARES_PROPERTY** -> gui.lobby_context.IItemsCache.items (Runtime property descriptor)
- gui.lobby_context.IItemsCache - **DECLARES_PROPERTY** -> gui.lobby_context.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.lobby_context.IItemsCache - **DECLARES_METHOD** -> gui.lobby_context.IItemsCache.update (Runtime class dictionary)
- gui.lobby_context.IItemsCache - **DECLARES_METHOD** -> gui.lobby_context.IItemsCache.fini (Runtime class dictionary)
- gui.lobby_context.IItemsCache - **DECLARES_METHOD** -> gui.lobby_context.IItemsCache.init (Runtime class dictionary)
- gui.lobby_context.IItemsCache - **DECLARES_METHOD** -> gui.lobby_context.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.lobby_context - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.lobby_context.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.lobby_context.ILobbyContext - **DECLARES_METHOD** -> gui.lobby_context.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.lobby_context.ILobbyContext - **DECLARES_METHOD** -> gui.lobby_context.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.lobby_context.ILobbyContext - **DECLARES_METHOD** -> gui.lobby_context.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.lobby_context.ILobbyContext - **DECLARES_METHOD** -> gui.lobby_context.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.lobby_context.ILobbyContext - **DECLARES_METHOD** -> gui.lobby_context.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.lobby_context.ILobbyContext - **DECLARES_METHOD** -> gui.lobby_context.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.lobby_context.ILobbyContext - **DECLARES_PROPERTY** -> gui.lobby_context.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.lobby_context.ILobbyContext - **DECLARES_METHOD** -> gui.lobby_context.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.lobby_context.ILobbyContext - **DECLARES_METHOD** -> gui.lobby_context.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.lobby_context.ILobbyContext - **DECLARES_METHOD** -> gui.lobby_context.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.lobby_context.ILobbyContext - **DECLARES_METHOD** -> gui.lobby_context.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.lobby_context.ILobbyContext - **DECLARES_METHOD** -> gui.lobby_context.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.lobby_context.ILobbyContext - **DECLARES_METHOD** -> gui.lobby_context.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.lobby_context.ILobbyContext - **DECLARES_METHOD** -> gui.lobby_context.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.lobby_context.ILobbyContext - **DECLARES_METHOD** -> gui.lobby_context.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.lobby_context.ILobbyContext - **DECLARES_METHOD** -> gui.lobby_context.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.lobby_context.ILobbyContext - **DECLARES_METHOD** -> gui.lobby_context.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.lobby_context.ILobbyContext - **DECLARES_METHOD** -> gui.lobby_context.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.lobby_context.ILobbyContext - **DECLARES_METHOD** -> gui.lobby_context.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.lobby_context.ILobbyContext - **DECLARES_METHOD** -> gui.lobby_context.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.lobby_context.ILobbyContext - **DECLARES_METHOD** -> gui.lobby_context.ILobbyContext.update (Runtime class dictionary)
- gui.lobby_context.ILobbyContext - **DECLARES_METHOD** -> gui.lobby_context.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.lobby_context.ILobbyContext - **DECLARES_METHOD** -> gui.lobby_context.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.lobby_context.ILobbyContext - **DECLARES_METHOD** -> gui.lobby_context.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.lobby_context.ILobbyContext - **DECLARES_METHOD** -> gui.lobby_context.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.lobby_context.ILobbyContext - **DECLARES_METHOD** -> gui.lobby_context.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.lobby_context.ILobbyContext - **DECLARES_METHOD** -> gui.lobby_context.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.lobby_context.ILobbyContext - **DECLARES_METHOD** -> gui.lobby_context.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.lobby_context.ILobbyContext - **DECLARES_METHOD** -> gui.lobby_context.ILobbyContext.clear (Runtime class dictionary)
- gui.lobby_context.ILobbyContext - **DECLARES_METHOD** -> gui.lobby_context.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.lobby_context.ILobbyContext - **DECLARES_METHOD** -> gui.lobby_context.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.lobby_context.ILobbyContext - **DECLARES_PROPERTY** -> gui.lobby_context.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.lobby_context.ILobbyContext - **DECLARES_METHOD** -> gui.lobby_context.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)