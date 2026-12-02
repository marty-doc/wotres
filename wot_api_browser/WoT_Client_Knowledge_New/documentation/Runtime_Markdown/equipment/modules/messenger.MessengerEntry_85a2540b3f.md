# messenger.MessengerEntry

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.MessengerEntry
- **Objects:** 90
- **Updated:** 2026-12-02 11:21:43

## Objects

### messenger.MessengerEntry

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/MessengerEntry.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "CurrentPlayerHelper", 
    "GUIDecorator", 
    "IConnectionManager", 
    "MESSENGER_SCOPE", 
    "MessageFiltersChain", 
    "MessengerEntry", 
    "ProtoPluginsDecorator", 
    "StorageDecorator", 
    "absolute_import", 
    "dependency", 
    "g_instance", 
    "g_playerEvents", 
    "g_settings"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.MessengerEntry.CurrentPlayerHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_CurrentPlayerHelper__setAccountAttrs", 
    "_CurrentPlayerHelper__setClanInfo", 
    "clear", 
    "initCachedData", 
    "initPersonalAccount", 
    "itemsCache", 
    "onAvatarBecomePlayer", 
    "onAvatarShowGUI", 
    "onDisconnected", 
    "playerCtx", 
    "usersStorage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.MessengerEntry.CurrentPlayerHelper._CurrentPlayerHelper__setAccountAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountAttrs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.MessengerEntry.CurrentPlayerHelper"
}

**Additional Topics:** Social Features and Communication

### messenger.MessengerEntry.CurrentPlayerHelper._CurrentPlayerHelper__setClanInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, info)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.MessengerEntry.CurrentPlayerHelper"
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

### messenger.MessengerEntry.CurrentPlayerHelper.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.MessengerEntry.CurrentPlayerHelper"
}

**Additional Topics:** Social Features and Communication

### messenger.MessengerEntry.CurrentPlayerHelper.initCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.MessengerEntry.CurrentPlayerHelper"
}

**Additional Topics:** Social Features and Communication

### messenger.MessengerEntry.CurrentPlayerHelper.initPersonalAccount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.MessengerEntry.CurrentPlayerHelper"
}

**Additional Topics:** Social Features and Communication

### messenger.MessengerEntry.CurrentPlayerHelper.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.MessengerEntry.CurrentPlayerHelper"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### messenger.MessengerEntry.CurrentPlayerHelper.onAvatarShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.MessengerEntry.CurrentPlayerHelper"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### messenger.MessengerEntry.CurrentPlayerHelper.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.MessengerEntry.CurrentPlayerHelper"
}

**Additional Topics:** Social Features and Communication

### messenger.MessengerEntry.GUIDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_GUIDecorator__current", 
    "addClientMessage", 
    "channelsCtrl", 
    "clear", 
    "close", 
    "getEntry", 
    "handleKey", 
    "init", 
    "invoke", 
    "isFocused", 
    "setEntry", 
    "show", 
    "switch"
  ], 
  "bases": [
    "messenger.gui.interfaces.IGUIEntryDecorator"
  ]
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### messenger.MessengerEntry.GUIDecorator._GUIDecorator__current

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.MessengerEntry.GUIDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### messenger.MessengerEntry.GUIDecorator.addClientMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.MessengerEntry.GUIDecorator"
}

**Additional Topics:** Client-Server Communication, Python API and Object Model, Social Features and Communication

### messenger.MessengerEntry.GUIDecorator.channelsCtrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.MessengerEntry.GUIDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### messenger.MessengerEntry.GUIDecorator.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.MessengerEntry.GUIDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### messenger.MessengerEntry.GUIDecorator.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nextScope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.MessengerEntry.GUIDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### messenger.MessengerEntry.GUIDecorator.getEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.MessengerEntry.GUIDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### messenger.MessengerEntry.GUIDecorator.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.MessengerEntry.GUIDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### messenger.MessengerEntry.GUIDecorator.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.MessengerEntry.GUIDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### messenger.MessengerEntry.GUIDecorator.invoke

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.MessengerEntry.GUIDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### messenger.MessengerEntry.GUIDecorator.isFocused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.MessengerEntry.GUIDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### messenger.MessengerEntry.GUIDecorator.setEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope, entry)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.MessengerEntry.GUIDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### messenger.MessengerEntry.GUIDecorator.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.MessengerEntry.GUIDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### messenger.MessengerEntry.GUIDecorator.switch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.MessengerEntry.GUIDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### messenger.MessengerEntry.IConnectionManager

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

**Additional Topics:** Networking and Protocols, Social Features and Communication

### messenger.MessengerEntry.IConnectionManager.areaID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.MessengerEntry.IConnectionManager"
}

**Additional Topics:** Networking and Protocols, Social Features and Communication

### messenger.MessengerEntry.IConnectionManager.availableHosts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.MessengerEntry.IConnectionManager"
}

**Additional Topics:** Networking and Protocols, Social Features and Communication

### messenger.MessengerEntry.IConnectionManager.checkClientServerVersions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientVersion, serverVersion)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.MessengerEntry.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Networking and Protocols, Social Features and Communication

### messenger.MessengerEntry.IConnectionManager.connectionMethod

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.MessengerEntry.IConnectionManager"
}

**Additional Topics:** Networking and Protocols, Social Features and Communication

### messenger.MessengerEntry.IConnectionManager.databaseID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.MessengerEntry.IConnectionManager"
}

**Additional Topics:** Networking and Protocols, Social Features and Communication

### messenger.MessengerEntry.IConnectionManager.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.MessengerEntry.IConnectionManager"
}

**Additional Topics:** Networking and Protocols, Social Features and Communication

### messenger.MessengerEntry.IConnectionManager.initiateConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, password, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.MessengerEntry.IConnectionManager"
}

**Additional Topics:** Networking and Protocols, Social Features and Communication

### messenger.MessengerEntry.IConnectionManager.isAvailablePeriphery

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.MessengerEntry.IConnectionManager"
}

**Additional Topics:** Networking and Protocols, Social Features and Communication

### messenger.MessengerEntry.IConnectionManager.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.MessengerEntry.IConnectionManager"
}

**Additional Topics:** Networking and Protocols, Social Features and Communication

### messenger.MessengerEntry.IConnectionManager.isDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.MessengerEntry.IConnectionManager"
}

**Additional Topics:** Networking and Protocols, Social Features and Communication

### messenger.MessengerEntry.IConnectionManager.isStandalone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.MessengerEntry.IConnectionManager"
}

**Additional Topics:** Networking and Protocols, Social Features and Communication

### messenger.MessengerEntry.IConnectionManager.lastLoginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.MessengerEntry.IConnectionManager"
}

**Additional Topics:** Networking and Protocols, Social Features and Communication

### messenger.MessengerEntry.IConnectionManager.loginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.MessengerEntry.IConnectionManager"
}

**Additional Topics:** Networking and Protocols, Social Features and Communication

### messenger.MessengerEntry.IConnectionManager.peripheryID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.MessengerEntry.IConnectionManager"
}

**Additional Topics:** Networking and Protocols, Social Features and Communication

### messenger.MessengerEntry.IConnectionManager.peripheryRoutingGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.MessengerEntry.IConnectionManager"
}

**Additional Topics:** Networking and Protocols, Social Features and Communication

### messenger.MessengerEntry.IConnectionManager.serverUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.MessengerEntry.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Networking and Protocols, Social Features and Communication

### messenger.MessengerEntry.IConnectionManager.serverUserNameShort

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.MessengerEntry.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Networking and Protocols, Graphics and Rendering, Social Features and Communication

### messenger.MessengerEntry.IConnectionManager.setKickedFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.MessengerEntry.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Networking and Protocols, Social Features and Communication

### messenger.MessengerEntry.IConnectionManager.setLastLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, email)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.MessengerEntry.IConnectionManager"
}

**Additional Topics:** Networking and Protocols, Social Features and Communication

### messenger.MessengerEntry.IConnectionManager.setPeripheryRoutingGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routingGroup, availableHosts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.MessengerEntry.IConnectionManager"
}

**Additional Topics:** Networking and Protocols, Social Features and Communication

### messenger.MessengerEntry.IConnectionManager.stopRetryConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.MessengerEntry.IConnectionManager"
}

**Additional Topics:** Networking and Protocols, Social Features and Communication

### messenger.MessengerEntry.IConnectionManager.url

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.MessengerEntry.IConnectionManager"
}

**Additional Topics:** Networking and Protocols, Social Features and Communication

### messenger.MessengerEntry.MESSENGER_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BATTLE", 
    "LOBBY", 
    "LOGIN", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.MessengerEntry.MessageFiltersChain

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_MessageFiltersChain__ms_onUserPreferencesUpdated", 
    "_MessageFiltersChain__pc_onAccountAttrsChanged", 
    "fini", 
    "init", 
    "playerCtx"
  ], 
  "bases": [
    "messenger.ext.filters.chain.FiltersChain"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.MessengerEntry.MessageFiltersChain._MessageFiltersChain__ms_onUserPreferencesUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.MessengerEntry.MessageFiltersChain"
}

**Additional Topics:** Social Features and Communication

### messenger.MessengerEntry.MessageFiltersChain._MessageFiltersChain__pc_onAccountAttrsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.MessengerEntry.MessageFiltersChain"
}

**Additional Topics:** Social Features and Communication

### messenger.MessengerEntry.MessageFiltersChain.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.MessengerEntry.MessageFiltersChain"
}

**Additional Topics:** Social Features and Communication

### messenger.MessengerEntry.MessageFiltersChain.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.MessengerEntry.MessageFiltersChain"
}

**Additional Topics:** Social Features and Communication

### messenger.MessengerEntry.MessengerEntry

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_MessengerEntry__cm_onDisconnected", 
    "_MessengerEntry__pe_onAccountBecomeNonPlayer", 
    "_MessengerEntry__pe_onAccountBecomePlayer", 
    "_MessengerEntry__pe_onAccountShowGUI", 
    "_MessengerEntry__pe_onAvatarBecomeNonPlayer", 
    "_MessengerEntry__pe_onAvatarBecomePlayer", 
    "_MessengerEntry__pe_onGuiCacheSyncCompleted", 
    "connectionMgr", 
    "fini", 
    "gui", 
    "init", 
    "onAccountShowGUI", 
    "onAvatarInitGUI", 
    "onAvatarShowGUI", 
    "protos", 
    "storage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.MessengerEntry.MessengerEntry._MessengerEntry__cm_onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.MessengerEntry.MessengerEntry"
}

**Additional Topics:** Social Features and Communication

### messenger.MessengerEntry.MessengerEntry._MessengerEntry__pe_onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.MessengerEntry.MessengerEntry"
}

**Additional Topics:** Social Features and Communication

### messenger.MessengerEntry.MessengerEntry._MessengerEntry__pe_onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.MessengerEntry.MessengerEntry"
}

**Additional Topics:** Social Features and Communication

### messenger.MessengerEntry.MessengerEntry._MessengerEntry__pe_onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.MessengerEntry.MessengerEntry"
}

**Additional Topics:** Social Features and Communication

### messenger.MessengerEntry.MessengerEntry._MessengerEntry__pe_onAvatarBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.MessengerEntry.MessengerEntry"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### messenger.MessengerEntry.MessengerEntry._MessengerEntry__pe_onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.MessengerEntry.MessengerEntry"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### messenger.MessengerEntry.MessengerEntry._MessengerEntry__pe_onGuiCacheSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.MessengerEntry.MessengerEntry"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.MessengerEntry.MessengerEntry.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.MessengerEntry.MessengerEntry"
}

**Additional Topics:** Social Features and Communication

### messenger.MessengerEntry.MessengerEntry.gui

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.MessengerEntry.MessengerEntry"
}

**Additional Topics:** User Interface, Social Features and Communication

### messenger.MessengerEntry.MessengerEntry.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.MessengerEntry.MessengerEntry"
}

**Additional Topics:** Social Features and Communication

### messenger.MessengerEntry.MessengerEntry.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.MessengerEntry.MessengerEntry"
}

**Additional Topics:** Social Features and Communication

### messenger.MessengerEntry.MessengerEntry.onAvatarInitGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.MessengerEntry.MessengerEntry"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### messenger.MessengerEntry.MessengerEntry.onAvatarShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.MessengerEntry.MessengerEntry"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### messenger.MessengerEntry.MessengerEntry.protos

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.MessengerEntry.MessengerEntry"
}

**Additional Topics:** Social Features and Communication

### messenger.MessengerEntry.MessengerEntry.storage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.MessengerEntry.MessengerEntry"
}

**Additional Topics:** Social Features and Communication

### messenger.MessengerEntry.ProtoPluginsDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "BW", 
    "BW_CHAT2", 
    "MIGRATION", 
    "XMPP", 
    "_invoke", 
    "clear", 
    "connect", 
    "disconnect", 
    "goToReplay", 
    "init", 
    "setFilters", 
    "view"
  ], 
  "bases": [
    "messenger.proto.interfaces.IProtoPlugin"
  ]
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### messenger.MessengerEntry.ProtoPluginsDecorator.BW

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.MessengerEntry.ProtoPluginsDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### messenger.MessengerEntry.ProtoPluginsDecorator.BW_CHAT2

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.MessengerEntry.ProtoPluginsDecorator"
}

**Additional Topics:** Social Features and Communication, Python API and Object Model

### messenger.MessengerEntry.ProtoPluginsDecorator.MIGRATION

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.MessengerEntry.ProtoPluginsDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### messenger.MessengerEntry.ProtoPluginsDecorator.XMPP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.MessengerEntry.ProtoPluginsDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### messenger.MessengerEntry.ProtoPluginsDecorator._invoke

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.MessengerEntry.ProtoPluginsDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### messenger.MessengerEntry.ProtoPluginsDecorator.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.MessengerEntry.ProtoPluginsDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### messenger.MessengerEntry.ProtoPluginsDecorator.connect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.MessengerEntry.ProtoPluginsDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### messenger.MessengerEntry.ProtoPluginsDecorator.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.MessengerEntry.ProtoPluginsDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### messenger.MessengerEntry.ProtoPluginsDecorator.goToReplay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.MessengerEntry.ProtoPluginsDecorator"
}

**Additional Topics:** Python API and Object Model, Replays and Battle Recording, Social Features and Communication

### messenger.MessengerEntry.ProtoPluginsDecorator.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.MessengerEntry.ProtoPluginsDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### messenger.MessengerEntry.ProtoPluginsDecorator.setFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msgFilterChain)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.MessengerEntry.ProtoPluginsDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### messenger.MessengerEntry.ProtoPluginsDecorator.view

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.MessengerEntry.ProtoPluginsDecorator"
}

**Additional Topics:** User Interface, Python API and Object Model, Social Features and Communication

### messenger.MessengerEntry.StorageDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_StorageDecorator__onRead", 
    "clear", 
    "init", 
    "restoreFromCache", 
    "switch"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### messenger.MessengerEntry.StorageDecorator._StorageDecorator__onRead

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.MessengerEntry.StorageDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### messenger.MessengerEntry.StorageDecorator.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.MessengerEntry.StorageDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### messenger.MessengerEntry.StorageDecorator.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.MessengerEntry.StorageDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### messenger.MessengerEntry.StorageDecorator.restoreFromCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.MessengerEntry.StorageDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication, Store and Purchases

### messenger.MessengerEntry.StorageDecorator.switch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.MessengerEntry.StorageDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### messenger.MessengerEntry.g_instance

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    {
      "name": "_MessengerEntry__storage", 
      "type": "messenger.storage.descriptor.StorageDecorator"
    }, 
    {
      "name": "_MessengerEntry__msgFiltersChain", 
      "type": "messenger.ext.filters.MessageFiltersChain"
    }, 
    {
      "name": "_MessengerEntry__playerHelper", 
      "type": "messenger.ext.player_helpers.CurrentPlayerHelper"
    }, 
    {
      "name": "_MessengerEntry__protoPlugins", 
      "type": "messenger.proto.ProtoPluginsDecorator"
    }, 
    {
      "name": "_MessengerEntry__gui", 
      "type": "messenger.gui.entry_decorator.GUIDecorator"
    }
  ], 
  "class": "messenger.MessengerEntry.MessengerEntry"
}

**Additional Topics:** Social Features and Communication

### messenger.MessengerEntry.g_playerEvents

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

**Additional Topics:** Events and Handlers, Social Features and Communication

## Relationships

- messenger.MessengerEntry.CurrentPlayerHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.MessengerEntry.CurrentPlayerHelper - **DECLARES_METHOD** -> messenger.MessengerEntry.CurrentPlayerHelper._CurrentPlayerHelper__setClanInfo (Runtime class dictionary)
- messenger.MessengerEntry.CurrentPlayerHelper - **DECLARES_METHOD** -> messenger.MessengerEntry.CurrentPlayerHelper.clear (Runtime class dictionary)
- messenger.MessengerEntry.CurrentPlayerHelper - **DECLARES_METHOD** -> messenger.MessengerEntry.CurrentPlayerHelper.initCachedData (Runtime class dictionary)
- messenger.MessengerEntry.CurrentPlayerHelper - **DECLARES_METHOD** -> messenger.MessengerEntry.CurrentPlayerHelper.onAvatarShowGUI (Runtime class dictionary)
- messenger.MessengerEntry.CurrentPlayerHelper - **DECLARES_METHOD** -> messenger.MessengerEntry.CurrentPlayerHelper.onAvatarBecomePlayer (Runtime class dictionary)
- messenger.MessengerEntry.CurrentPlayerHelper - **DECLARES_METHOD** -> messenger.MessengerEntry.CurrentPlayerHelper.onDisconnected (Runtime class dictionary)
- messenger.MessengerEntry.CurrentPlayerHelper - **DECLARES_METHOD** -> messenger.MessengerEntry.CurrentPlayerHelper._CurrentPlayerHelper__setAccountAttrs (Runtime class dictionary)
- messenger.MessengerEntry.CurrentPlayerHelper - **DECLARES_METHOD** -> messenger.MessengerEntry.CurrentPlayerHelper.initPersonalAccount (Runtime class dictionary)
- messenger.MessengerEntry.MessengerEntry - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.MessengerEntry.MessengerEntry - **DECLARES_METHOD** -> messenger.MessengerEntry.MessengerEntry._MessengerEntry__pe_onGuiCacheSyncCompleted (Runtime class dictionary)
- messenger.MessengerEntry.MessengerEntry - **DECLARES_METHOD** -> messenger.MessengerEntry.MessengerEntry.onAccountShowGUI (Runtime class dictionary)
- messenger.MessengerEntry.MessengerEntry - **DECLARES_METHOD** -> messenger.MessengerEntry.MessengerEntry.onAvatarInitGUI (Runtime class dictionary)
- messenger.MessengerEntry.MessengerEntry - **DECLARES_PROPERTY** -> messenger.MessengerEntry.MessengerEntry.protos (Runtime property descriptor)
- messenger.MessengerEntry.MessengerEntry - **DECLARES_METHOD** -> messenger.MessengerEntry.MessengerEntry._MessengerEntry__pe_onAccountBecomeNonPlayer (Runtime class dictionary)
- messenger.MessengerEntry.MessengerEntry - **DECLARES_METHOD** -> messenger.MessengerEntry.MessengerEntry.fini (Runtime class dictionary)
- messenger.MessengerEntry.MessengerEntry - **DECLARES_METHOD** -> messenger.MessengerEntry.MessengerEntry._MessengerEntry__pe_onAvatarBecomePlayer (Runtime class dictionary)
- messenger.MessengerEntry.MessengerEntry - **DECLARES_PROPERTY** -> messenger.MessengerEntry.MessengerEntry.gui (Runtime property descriptor)
- messenger.MessengerEntry.MessengerEntry - **DECLARES_PROPERTY** -> messenger.MessengerEntry.MessengerEntry.storage (Runtime property descriptor)
- messenger.MessengerEntry.MessengerEntry - **DECLARES_METHOD** -> messenger.MessengerEntry.MessengerEntry.init (Runtime class dictionary)
- messenger.MessengerEntry.MessengerEntry - **DECLARES_METHOD** -> messenger.MessengerEntry.MessengerEntry._MessengerEntry__pe_onAccountShowGUI (Runtime class dictionary)
- messenger.MessengerEntry.MessengerEntry - **DECLARES_METHOD** -> messenger.MessengerEntry.MessengerEntry.onAvatarShowGUI (Runtime class dictionary)
- messenger.MessengerEntry.MessengerEntry - **DECLARES_METHOD** -> messenger.MessengerEntry.MessengerEntry._MessengerEntry__pe_onAvatarBecomeNonPlayer (Runtime class dictionary)
- messenger.MessengerEntry.MessengerEntry - **DECLARES_METHOD** -> messenger.MessengerEntry.MessengerEntry._MessengerEntry__pe_onAccountBecomePlayer (Runtime class dictionary)
- messenger.MessengerEntry.MessengerEntry - **DECLARES_METHOD** -> messenger.MessengerEntry.MessengerEntry._MessengerEntry__cm_onDisconnected (Runtime class dictionary)
- messenger.MessengerEntry.MESSENGER_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.MessengerEntry.ProtoPluginsDecorator - **INHERITS** -> messenger.proto.interfaces.IProtoPlugin (Runtime class __bases__)
- messenger.MessengerEntry.ProtoPluginsDecorator - **DECLARES_METHOD** -> messenger.MessengerEntry.ProtoPluginsDecorator.disconnect (Runtime class dictionary)
- messenger.MessengerEntry.ProtoPluginsDecorator - **DECLARES_METHOD** -> messenger.MessengerEntry.ProtoPluginsDecorator.connect (Runtime class dictionary)
- messenger.MessengerEntry.ProtoPluginsDecorator - **DECLARES_PROPERTY** -> messenger.MessengerEntry.ProtoPluginsDecorator.XMPP (Runtime property descriptor)
- messenger.MessengerEntry.ProtoPluginsDecorator - **DECLARES_METHOD** -> messenger.MessengerEntry.ProtoPluginsDecorator.clear (Runtime class dictionary)
- messenger.MessengerEntry.ProtoPluginsDecorator - **DECLARES_METHOD** -> messenger.MessengerEntry.ProtoPluginsDecorator._invoke (Runtime class dictionary)
- messenger.MessengerEntry.ProtoPluginsDecorator - **DECLARES_METHOD** -> messenger.MessengerEntry.ProtoPluginsDecorator.init (Runtime class dictionary)
- messenger.MessengerEntry.ProtoPluginsDecorator - **DECLARES_PROPERTY** -> messenger.MessengerEntry.ProtoPluginsDecorator.BW (Runtime property descriptor)
- messenger.MessengerEntry.ProtoPluginsDecorator - **DECLARES_PROPERTY** -> messenger.MessengerEntry.ProtoPluginsDecorator.MIGRATION (Runtime property descriptor)
- messenger.MessengerEntry.ProtoPluginsDecorator - **DECLARES_PROPERTY** -> messenger.MessengerEntry.ProtoPluginsDecorator.BW_CHAT2 (Runtime property descriptor)
- messenger.MessengerEntry.ProtoPluginsDecorator - **DECLARES_METHOD** -> messenger.MessengerEntry.ProtoPluginsDecorator.setFilters (Runtime class dictionary)
- messenger.MessengerEntry.ProtoPluginsDecorator - **DECLARES_METHOD** -> messenger.MessengerEntry.ProtoPluginsDecorator.goToReplay (Runtime class dictionary)
- messenger.MessengerEntry.ProtoPluginsDecorator - **DECLARES_METHOD** -> messenger.MessengerEntry.ProtoPluginsDecorator.view (Runtime class dictionary)
- messenger.MessengerEntry.GUIDecorator - **INHERITS** -> messenger.gui.interfaces.IGUIEntryDecorator (Runtime class __bases__)
- messenger.MessengerEntry.GUIDecorator - **DECLARES_METHOD** -> messenger.MessengerEntry.GUIDecorator.addClientMessage (Runtime class dictionary)
- messenger.MessengerEntry.GUIDecorator - **DECLARES_METHOD** -> messenger.MessengerEntry.GUIDecorator.invoke (Runtime class dictionary)
- messenger.MessengerEntry.GUIDecorator - **DECLARES_PROPERTY** -> messenger.MessengerEntry.GUIDecorator.channelsCtrl (Runtime property descriptor)
- messenger.MessengerEntry.GUIDecorator - **DECLARES_METHOD** -> messenger.MessengerEntry.GUIDecorator.getEntry (Runtime class dictionary)
- messenger.MessengerEntry.GUIDecorator - **DECLARES_METHOD** -> messenger.MessengerEntry.GUIDecorator.clear (Runtime class dictionary)
- messenger.MessengerEntry.GUIDecorator - **DECLARES_METHOD** -> messenger.MessengerEntry.GUIDecorator.show (Runtime class dictionary)
- messenger.MessengerEntry.GUIDecorator - **DECLARES_METHOD** -> messenger.MessengerEntry.GUIDecorator.isFocused (Runtime class dictionary)
- messenger.MessengerEntry.GUIDecorator - **DECLARES_METHOD** -> messenger.MessengerEntry.GUIDecorator.switch (Runtime class dictionary)
- messenger.MessengerEntry.GUIDecorator - **DECLARES_METHOD** -> messenger.MessengerEntry.GUIDecorator.init (Runtime class dictionary)
- messenger.MessengerEntry.GUIDecorator - **DECLARES_METHOD** -> messenger.MessengerEntry.GUIDecorator.setEntry (Runtime class dictionary)
- messenger.MessengerEntry.GUIDecorator - **DECLARES_METHOD** -> messenger.MessengerEntry.GUIDecorator.handleKey (Runtime class dictionary)
- messenger.MessengerEntry.GUIDecorator - **DECLARES_METHOD** -> messenger.MessengerEntry.GUIDecorator.close (Runtime class dictionary)
- messenger.MessengerEntry.GUIDecorator - **DECLARES_METHOD** -> messenger.MessengerEntry.GUIDecorator._GUIDecorator__current (Runtime class dictionary)
- messenger.MessengerEntry - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- messenger.MessengerEntry.MessageFiltersChain - **INHERITS** -> messenger.ext.filters.chain.FiltersChain (Runtime class __bases__)
- messenger.MessengerEntry.MessageFiltersChain - **DECLARES_METHOD** -> messenger.MessengerEntry.MessageFiltersChain.fini (Runtime class dictionary)
- messenger.MessengerEntry.MessageFiltersChain - **DECLARES_METHOD** -> messenger.MessengerEntry.MessageFiltersChain._MessageFiltersChain__ms_onUserPreferencesUpdated (Runtime class dictionary)
- messenger.MessengerEntry.MessageFiltersChain - **DECLARES_METHOD** -> messenger.MessengerEntry.MessageFiltersChain.init (Runtime class dictionary)
- messenger.MessengerEntry.MessageFiltersChain - **DECLARES_METHOD** -> messenger.MessengerEntry.MessageFiltersChain._MessageFiltersChain__pc_onAccountAttrsChanged (Runtime class dictionary)
- messenger.MessengerEntry.StorageDecorator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.MessengerEntry.StorageDecorator - **DECLARES_METHOD** -> messenger.MessengerEntry.StorageDecorator._StorageDecorator__onRead (Runtime class dictionary)
- messenger.MessengerEntry.StorageDecorator - **DECLARES_METHOD** -> messenger.MessengerEntry.StorageDecorator.clear (Runtime class dictionary)
- messenger.MessengerEntry.StorageDecorator - **DECLARES_METHOD** -> messenger.MessengerEntry.StorageDecorator.restoreFromCache (Runtime class dictionary)
- messenger.MessengerEntry.StorageDecorator - **DECLARES_METHOD** -> messenger.MessengerEntry.StorageDecorator.init (Runtime class dictionary)
- messenger.MessengerEntry.StorageDecorator - **DECLARES_METHOD** -> messenger.MessengerEntry.StorageDecorator.switch (Runtime class dictionary)
- messenger.MessengerEntry - **EXPOSES_RUNTIME_INSTANCE** -> messenger.MessengerEntry.MessengerEntry (Instance found in module global namespace)
- messenger.MessengerEntry - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- messenger.MessengerEntry.IConnectionManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.MessengerEntry.IConnectionManager - **DECLARES_METHOD** -> messenger.MessengerEntry.IConnectionManager.initiateConnection (Runtime class dictionary)
- messenger.MessengerEntry.IConnectionManager - **DECLARES_METHOD** -> messenger.MessengerEntry.IConnectionManager.isConnected (Runtime class dictionary)
- messenger.MessengerEntry.IConnectionManager - **DECLARES_PROPERTY** -> messenger.MessengerEntry.IConnectionManager.serverUserName (Runtime property descriptor)
- messenger.MessengerEntry.IConnectionManager - **DECLARES_METHOD** -> messenger.MessengerEntry.IConnectionManager.setLastLogin (Runtime class dictionary)
- messenger.MessengerEntry.IConnectionManager - **DECLARES_PROPERTY** -> messenger.MessengerEntry.IConnectionManager.connectionMethod (Runtime property descriptor)
- messenger.MessengerEntry.IConnectionManager - **DECLARES_METHOD** -> messenger.MessengerEntry.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- messenger.MessengerEntry.IConnectionManager - **DECLARES_PROPERTY** -> messenger.MessengerEntry.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- messenger.MessengerEntry.IConnectionManager - **DECLARES_PROPERTY** -> messenger.MessengerEntry.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- messenger.MessengerEntry.IConnectionManager - **DECLARES_METHOD** -> messenger.MessengerEntry.IConnectionManager.isDisconnected (Runtime class dictionary)
- messenger.MessengerEntry.IConnectionManager - **DECLARES_PROPERTY** -> messenger.MessengerEntry.IConnectionManager.areaID (Runtime property descriptor)
- messenger.MessengerEntry.IConnectionManager - **DECLARES_PROPERTY** -> messenger.MessengerEntry.IConnectionManager.loginName (Runtime property descriptor)
- messenger.MessengerEntry.IConnectionManager - **DECLARES_METHOD** -> messenger.MessengerEntry.IConnectionManager.disconnect (Runtime class dictionary)
- messenger.MessengerEntry.IConnectionManager - **DECLARES_METHOD** -> messenger.MessengerEntry.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- messenger.MessengerEntry.IConnectionManager - **DECLARES_PROPERTY** -> messenger.MessengerEntry.IConnectionManager.url (Runtime property descriptor)
- messenger.MessengerEntry.IConnectionManager - **DECLARES_METHOD** -> messenger.MessengerEntry.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- messenger.MessengerEntry.IConnectionManager - **DECLARES_PROPERTY** -> messenger.MessengerEntry.IConnectionManager.lastLoginName (Runtime property descriptor)
- messenger.MessengerEntry.IConnectionManager - **DECLARES_PROPERTY** -> messenger.MessengerEntry.IConnectionManager.availableHosts (Runtime property descriptor)
- messenger.MessengerEntry.IConnectionManager - **DECLARES_METHOD** -> messenger.MessengerEntry.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- messenger.MessengerEntry.IConnectionManager - **DECLARES_PROPERTY** -> messenger.MessengerEntry.IConnectionManager.databaseID (Runtime property descriptor)
- messenger.MessengerEntry.IConnectionManager - **DECLARES_METHOD** -> messenger.MessengerEntry.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- messenger.MessengerEntry.IConnectionManager - **DECLARES_PROPERTY** -> messenger.MessengerEntry.IConnectionManager.peripheryID (Runtime property descriptor)
- messenger.MessengerEntry.IConnectionManager - **DECLARES_METHOD** -> messenger.MessengerEntry.IConnectionManager.isStandalone (Runtime class dictionary)