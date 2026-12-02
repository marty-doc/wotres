# gui.wgcg.external_battle_handlers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.wgcg.external_battle_handlers
- **Objects:** 56
- **Updated:** 2026-12-02 11:17:52

## Objects

### gui.wgcg.external_battle_handlers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/wgcg/external_battle_handlers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "BaseExternalBattleUnitRequestHandlers", 
    "ExternalBattleStorageName", 
    "IConnectionManager", 
    "RequestHandlers", 
    "WebRequestDataType", 
    "dependency", 
    "partial"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_BaseExternalBattleUnitRequestHandlers__assign", 
    "_BaseExternalBattleUnitRequestHandlers__battleQueue", 
    "_BaseExternalBattleUnitRequestHandlers__changeOpened", 
    "_BaseExternalBattleUnitRequestHandlers__getExternalBattleUnitStatistics", 
    "_BaseExternalBattleUnitRequestHandlers__getFrozenVehicles", 
    "_BaseExternalBattleUnitRequestHandlers__getPeripheryIDStr", 
    "_BaseExternalBattleUnitRequestHandlers__getSlotVehicleFilters", 
    "_BaseExternalBattleUnitRequestHandlers__giveLeadership", 
    "_BaseExternalBattleUnitRequestHandlers__joinBattle", 
    "_BaseExternalBattleUnitRequestHandlers__kick", 
    "_BaseExternalBattleUnitRequestHandlers__leave", 
    "_BaseExternalBattleUnitRequestHandlers__leaveMode", 
    "_BaseExternalBattleUnitRequestHandlers__matchmakingInfo", 
    "_BaseExternalBattleUnitRequestHandlers__sendInvite", 
    "_BaseExternalBattleUnitRequestHandlers__setEquipmentCommander", 
    "_BaseExternalBattleUnitRequestHandlers__setPlayerState", 
    "_BaseExternalBattleUnitRequestHandlers__setReserve", 
    "_BaseExternalBattleUnitRequestHandlers__setSlotVehicleTypeFilter", 
    "_BaseExternalBattleUnitRequestHandlers__setSlotVehiclesFilter", 
    "_BaseExternalBattleUnitRequestHandlers__setVehicle", 
    "_BaseExternalBattleUnitRequestHandlers__stopPlayersMatching", 
    "_BaseExternalBattleUnitRequestHandlers__takeLeadership", 
    "_BaseExternalBattleUnitRequestHandlers__unassign", 
    "_BaseExternalBattleUnitRequestHandlers__unfreezeVehicle", 
    "_BaseExternalBattleUnitRequestHandlers__unsetReserve", 
    "_BaseExternalBattleUnitRequestHandlers__updateExternalBattleBase", 
    "connectionMgr", 
    "get"
  ], 
  "bases": [
    "gui.wgcg.base.handlers.RequestHandlers"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__assign

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, api, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__battleQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, api, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__changeOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, api, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__getExternalBattleUnitStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, api, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers"
}

**Additional Topics:** Statistics and Analytics, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__getFrozenVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, api, ctx, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__getPeripheryIDStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__getSlotVehicleFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, api, ctx, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__giveLeadership

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, api, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__joinBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, api, ctx, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__kick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, api, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__leave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, api, ctx, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__leaveMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, api, ctx, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__matchmakingInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, api, ctx, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__sendInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, api, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__setEquipmentCommander

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, api, ctx, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers"
}

**Additional Topics:** Equipment and Consumables, Client-Server Communication, Crew and Skills, Events and Handlers

### gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__setPlayerState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, api, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__setReserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, api, ctx, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__setSlotVehicleTypeFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, api, ctx, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__setSlotVehiclesFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, api, ctx, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__setVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, api, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__stopPlayersMatching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, api, ctx, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__takeLeadership

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, api, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__unassign

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, api, ctx, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__unfreezeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, api, ctx, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__unsetReserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, api, ctx, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__updateExternalBattleBase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, api, ctx, callback, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.external_battle_handlers.ExternalBattleStorageName

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "STRONGHOLD", 
    "TOURNAMENT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.external_battle_handlers.IConnectionManager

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Networking and Protocols

### gui.wgcg.external_battle_handlers.IConnectionManager.areaID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.external_battle_handlers.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Networking and Protocols

### gui.wgcg.external_battle_handlers.IConnectionManager.availableHosts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.external_battle_handlers.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Networking and Protocols

### gui.wgcg.external_battle_handlers.IConnectionManager.checkClientServerVersions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientVersion, serverVersion)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.external_battle_handlers.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.external_battle_handlers.IConnectionManager.connectionMethod

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.external_battle_handlers.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Networking and Protocols

### gui.wgcg.external_battle_handlers.IConnectionManager.databaseID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.external_battle_handlers.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Networking and Protocols

### gui.wgcg.external_battle_handlers.IConnectionManager.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.external_battle_handlers.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Networking and Protocols

### gui.wgcg.external_battle_handlers.IConnectionManager.initiateConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, password, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.external_battle_handlers.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Networking and Protocols

### gui.wgcg.external_battle_handlers.IConnectionManager.isAvailablePeriphery

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.external_battle_handlers.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Networking and Protocols

### gui.wgcg.external_battle_handlers.IConnectionManager.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.external_battle_handlers.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Networking and Protocols

### gui.wgcg.external_battle_handlers.IConnectionManager.isDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.external_battle_handlers.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Networking and Protocols

### gui.wgcg.external_battle_handlers.IConnectionManager.isStandalone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.external_battle_handlers.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Networking and Protocols

### gui.wgcg.external_battle_handlers.IConnectionManager.lastLoginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.external_battle_handlers.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Networking and Protocols

### gui.wgcg.external_battle_handlers.IConnectionManager.loginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.external_battle_handlers.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Networking and Protocols

### gui.wgcg.external_battle_handlers.IConnectionManager.peripheryID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.external_battle_handlers.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Networking and Protocols

### gui.wgcg.external_battle_handlers.IConnectionManager.peripheryRoutingGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.external_battle_handlers.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Networking and Protocols

### gui.wgcg.external_battle_handlers.IConnectionManager.serverUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.external_battle_handlers.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.external_battle_handlers.IConnectionManager.serverUserNameShort

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.external_battle_handlers.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.external_battle_handlers.IConnectionManager.setKickedFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.external_battle_handlers.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.external_battle_handlers.IConnectionManager.setLastLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, email)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.external_battle_handlers.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Networking and Protocols

### gui.wgcg.external_battle_handlers.IConnectionManager.setPeripheryRoutingGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routingGroup, availableHosts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.external_battle_handlers.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Networking and Protocols

### gui.wgcg.external_battle_handlers.IConnectionManager.stopRetryConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.external_battle_handlers.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Networking and Protocols

### gui.wgcg.external_battle_handlers.IConnectionManager.url

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.external_battle_handlers.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Networking and Protocols

### gui.wgcg.external_battle_handlers.RequestHandlers

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.external_battle_handlers.WebRequestDataType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 123, 
  "attribute_names": [
    "ACCEPT_APPLICATION", 
    "ACCEPT_INVITE", 
    "ACCOUNT_APPLICATIONS_COUNT", 
    "ACCOUNT_INVITES", 
    "AGATE_GET_INVENTORY_ENTITLEMENTS_V5", 
    "AGATE_INVENTORY_ENTITLEMENTS", 
    "CLANS_INFO", 
    "CLAN_ACCOUNTS", 
    "CLAN_APPLICATIONS", 
    "CLAN_FAVOURITE_ATTRS", 
    "CLAN_GLOBAL_MAP_STATS", 
    "CLAN_GM_FRONTS", 
    "CLAN_INFO", 
    "CLAN_INVITATIONS_COUNT", 
    "CLAN_INVITES", 
    "CLAN_MEMBERS", 
    "CLAN_MEMBERS_RATING", 
    "CLAN_PROVINCES", 
    "CLAN_RATINGS", 
    "CLAN_SUPPLY_CLAIM_QUESTS_REWARDS", 
    "CLAN_SUPPLY_GET_PROGRESSION_PROGRESS", 
    "CLAN_SUPPLY_GET_PROGRESSION_SETTINGS", 
    "CLAN_SUPPLY_GET_QUESTS", 
    "CLAN_SUPPLY_GET_SETTINGS", 
    "CLAN_SUPPLY_POST_QUESTS", 
    "CLAN_SUPPLY_PURCHASE_PROGRESSION_STAGE", 
    "CRAFTMACHINE_MODULES_INFO", 
    "CREATE_APPLICATIONS", 
    "CREATE_INVITES", 
    "DECLINE_APPLICATION", 
    "DECLINE_INVITE", 
    "DECLINE_INVITES", 
    "DELETE_BEST_FRIEND", 
    "EVENT_BOARDS_GET_EVENTS_DATA", 
    "EVENT_BOARDS_GET_HANGAR_FLAG", 
    "EVENT_BOARDS_GET_LEADERBOARD", 
    "EVENT_BOARDS_GET_MY_EVENT_TOP", 
    "EVENT_BOARDS_GET_MY_LEADERBOARD_POSITION", 
    "EVENT_BOARDS_GET_PLAYER_DATA", 
    "EVENT_BOARDS_GET_PLAYER_PROGRESSION", 
    "EVENT_BOARDS_JOIN_EVENT", 
    "EVENT_BOARDS_LEAVE_EVENT", 
    "FRIEND_LIST", 
    "FRIEND_STATE", 
    "GET_ACCOUNT_APPLICATIONS", 
    "GET_RECOMMENDED_CLANS", 
    "GIFT_SYSTEM_POST_GIFT", 
    "GIFT_SYSTEM_STATE", 
    "HOF_USER_EXCLUDE", 
    "HOF_USER_INFO", 
    "HOF_USER_RESTORE", 
    "INGAME_TOURNAMENT_GET_DATA", 
    "LOGIN", 
    "LOGOUT", 
    "MAPBOX_PROGRESSION", 
    "MAPBOX_SURVEY_COMPLETE", 
    "MAPBOX_SURVEY_URL", 
    "PING", 
    "PLATFORM_FETCH_PRODUCT_LIST", 
    "PLATFORM_GET_USER_SUBSCRIPTIONS", 
    "POST_GATHER_FRIEND_NY_RESOURCES", 
    "PROMO_GET_TEASER", 
    "PROMO_GET_UNREAD", 
    "PROMO_SEND_LOG", 
    "PROMO_TEASER_SHOWN", 
    "PUT_BEST_FRIEND", 
    "RANKED_LEAGUE_POSITION", 
    "RANKED_YEAR_POSITION", 
    "SEARCH_CLANS", 
    "SPA_GET_ACCOUNT_ATTRIBUTE", 
    "STRONGHOLD_ASSIGN", 
    "STRONGHOLD_BATTLE_QUEUE", 
    "STRONGHOLD_CHANGE_OPENED", 
    "STRONGHOLD_EVENT_CLAN_INFO", 
    "STRONGHOLD_EVENT_GET_FROZEN_VEHICLES", 
    "STRONGHOLD_EVENT_SETTINGS", 
    "STRONGHOLD_EVENT_UNFREEZE_VEHICLE", 
    "STRONGHOLD_GIVE_LEADERSHIP", 
    "STRONGHOLD_INFO", 
    "STRONGHOLD_JOIN_BATTLE", 
    "STRONGHOLD_KICK", 
    "STRONGHOLD_LEAVE", 
    "STRONGHOLD_LEAVE_MODE", 
    "STRONGHOLD_MATCHMAKING_INFO", 
    "STRONGHOLD_SEND_INVITE", 
    "STRONGHOLD_SET_EQUIPMENT_COMMANDER", 
    "STRONGHOLD_SET_PLAYER_STATE", 
    "STRONGHOLD_SET_RESERVE", 
    "STRONGHOLD_SET_SLOT_VEHICLES_FILTER", 
    "STRONGHOLD_SET_SLOT_VEHICLE_TYPE_FILTER", 
    "STRONGHOLD_SET_VEHICLE", 
    "STRONGHOLD_SLOT_VEHICLE_FILTERS_UPDATE", 
    "STRONGHOLD_STATISTICS", 
    "STRONGHOLD_STOP_PLAYERS_MATCHING", 
    "STRONGHOLD_TAKE_LEADERSHIP", 
    "STRONGHOLD_UNASSIGN", 
    "STRONGHOLD_UNSET_RESERVE", 
    "STRONGHOLD_UPDATE", 
    "TOURNAMENT_ASSIGN", 
    "TOURNAMENT_BATTLE_QUEUE", 
    "TOURNAMENT_CHANGE_OPENED", 
    "TOURNAMENT_GIVE_LEADERSHIP", 
    "TOURNAMENT_JOIN_BATTLE", 
    "TOURNAMENT_KICK", 
    "TOURNAMENT_LEAVE", 
    "TOURNAMENT_LEAVE_MODE", 
    "TOURNAMENT_MATCHMAKING_INFO", 
    "TOURNAMENT_SEND_INVITE", 
    "TOURNAMENT_SET_PLAYER_STATE", 
    "TOURNAMENT_SET_SLOT_VEHICLES_FILTER", 
    "TOURNAMENT_SET_SLOT_VEHICLE_TYPE_FILTER", 
    "TOURNAMENT_SET_VEHICLE", 
    "TOURNAMENT_SLOT_VEHICLE_FILTERS_UPDATE", 
    "TOURNAMENT_STOP_PLAYERS_MATCHING", 
    "TOURNAMENT_TAKE_LEADERSHIP", 
    "TOURNAMENT_UPDATE", 
    "UI_LOGGING_SESSION", 
    "W2GT_DATA", 
    "WOTLDA_GET_LOADOUTS", 
    "WOT_SHOP_BUY_STOREFRONT_PRODUCT", 
    "WOT_SHOP_GET_STOREFRONT_PRODUCTS"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.wgcg.external_battle_handlers.partial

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

## Relationships

- gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers - **INHERITS** -> gui.wgcg.base.handlers.RequestHandlers (Runtime class __bases__)
- gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__unfreezeVehicle (Runtime class dictionary)
- gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__getFrozenVehicles (Runtime class dictionary)
- gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__getPeripheryIDStr (Runtime class dictionary)
- gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__kick (Runtime class dictionary)
- gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__joinBattle (Runtime class dictionary)
- gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__setSlotVehicleTypeFilter (Runtime class dictionary)
- gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__matchmakingInfo (Runtime class dictionary)
- gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__takeLeadership (Runtime class dictionary)
- gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__assign (Runtime class dictionary)
- gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__unsetReserve (Runtime class dictionary)
- gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__setReserve (Runtime class dictionary)
- gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__battleQueue (Runtime class dictionary)
- gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__setEquipmentCommander (Runtime class dictionary)
- gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__getSlotVehicleFilters (Runtime class dictionary)
- gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__getExternalBattleUnitStatistics (Runtime class dictionary)
- gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__leaveMode (Runtime class dictionary)
- gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__giveLeadership (Runtime class dictionary)
- gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__leave (Runtime class dictionary)
- gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers.get (Runtime class dictionary)
- gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__updateExternalBattleBase (Runtime class dictionary)
- gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__stopPlayersMatching (Runtime class dictionary)
- gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__sendInvite (Runtime class dictionary)
- gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__setVehicle (Runtime class dictionary)
- gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__unassign (Runtime class dictionary)
- gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__changeOpened (Runtime class dictionary)
- gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__setPlayerState (Runtime class dictionary)
- gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers - **DECLARES_METHOD** -> gui.wgcg.external_battle_handlers.BaseExternalBattleUnitRequestHandlers._BaseExternalBattleUnitRequestHandlers__setSlotVehiclesFilter (Runtime class dictionary)
- gui.wgcg.external_battle_handlers.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.wgcg.external_battle_handlers.WebRequestDataType - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.wgcg.external_battle_handlers.ExternalBattleStorageName - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.wgcg.external_battle_handlers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.wgcg.external_battle_handlers.RequestHandlers - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.wgcg.external_battle_handlers.IConnectionManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.wgcg.external_battle_handlers.IConnectionManager - **DECLARES_METHOD** -> gui.wgcg.external_battle_handlers.IConnectionManager.initiateConnection (Runtime class dictionary)
- gui.wgcg.external_battle_handlers.IConnectionManager - **DECLARES_METHOD** -> gui.wgcg.external_battle_handlers.IConnectionManager.isConnected (Runtime class dictionary)
- gui.wgcg.external_battle_handlers.IConnectionManager - **DECLARES_PROPERTY** -> gui.wgcg.external_battle_handlers.IConnectionManager.serverUserName (Runtime property descriptor)
- gui.wgcg.external_battle_handlers.IConnectionManager - **DECLARES_METHOD** -> gui.wgcg.external_battle_handlers.IConnectionManager.setLastLogin (Runtime class dictionary)
- gui.wgcg.external_battle_handlers.IConnectionManager - **DECLARES_PROPERTY** -> gui.wgcg.external_battle_handlers.IConnectionManager.connectionMethod (Runtime property descriptor)
- gui.wgcg.external_battle_handlers.IConnectionManager - **DECLARES_METHOD** -> gui.wgcg.external_battle_handlers.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- gui.wgcg.external_battle_handlers.IConnectionManager - **DECLARES_PROPERTY** -> gui.wgcg.external_battle_handlers.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- gui.wgcg.external_battle_handlers.IConnectionManager - **DECLARES_PROPERTY** -> gui.wgcg.external_battle_handlers.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- gui.wgcg.external_battle_handlers.IConnectionManager - **DECLARES_METHOD** -> gui.wgcg.external_battle_handlers.IConnectionManager.isDisconnected (Runtime class dictionary)
- gui.wgcg.external_battle_handlers.IConnectionManager - **DECLARES_PROPERTY** -> gui.wgcg.external_battle_handlers.IConnectionManager.areaID (Runtime property descriptor)
- gui.wgcg.external_battle_handlers.IConnectionManager - **DECLARES_PROPERTY** -> gui.wgcg.external_battle_handlers.IConnectionManager.loginName (Runtime property descriptor)
- gui.wgcg.external_battle_handlers.IConnectionManager - **DECLARES_METHOD** -> gui.wgcg.external_battle_handlers.IConnectionManager.disconnect (Runtime class dictionary)
- gui.wgcg.external_battle_handlers.IConnectionManager - **DECLARES_METHOD** -> gui.wgcg.external_battle_handlers.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- gui.wgcg.external_battle_handlers.IConnectionManager - **DECLARES_PROPERTY** -> gui.wgcg.external_battle_handlers.IConnectionManager.url (Runtime property descriptor)
- gui.wgcg.external_battle_handlers.IConnectionManager - **DECLARES_METHOD** -> gui.wgcg.external_battle_handlers.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- gui.wgcg.external_battle_handlers.IConnectionManager - **DECLARES_PROPERTY** -> gui.wgcg.external_battle_handlers.IConnectionManager.lastLoginName (Runtime property descriptor)
- gui.wgcg.external_battle_handlers.IConnectionManager - **DECLARES_PROPERTY** -> gui.wgcg.external_battle_handlers.IConnectionManager.availableHosts (Runtime property descriptor)
- gui.wgcg.external_battle_handlers.IConnectionManager - **DECLARES_METHOD** -> gui.wgcg.external_battle_handlers.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- gui.wgcg.external_battle_handlers.IConnectionManager - **DECLARES_PROPERTY** -> gui.wgcg.external_battle_handlers.IConnectionManager.databaseID (Runtime property descriptor)
- gui.wgcg.external_battle_handlers.IConnectionManager - **DECLARES_METHOD** -> gui.wgcg.external_battle_handlers.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- gui.wgcg.external_battle_handlers.IConnectionManager - **DECLARES_PROPERTY** -> gui.wgcg.external_battle_handlers.IConnectionManager.peripheryID (Runtime property descriptor)
- gui.wgcg.external_battle_handlers.IConnectionManager - **DECLARES_METHOD** -> gui.wgcg.external_battle_handlers.IConnectionManager.isStandalone (Runtime class dictionary)