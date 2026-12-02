# web.web_client_api.strongholds

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Clans and Team Play
- **Identifier:** REPL://module/web.web_client_api.strongholds
- **Objects:** 71
- **Updated:** 2026-12-02 11:23:46

## Objects

### web.web_client_api.strongholds

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/web/web_client_api/strongholds/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "CreateBaseExternalUnitCtx", 
    "DialogsInterface", 
    "Field", 
    "IConnectionManager", 
    "IItemsCache", 
    "IReloginController", 
    "JOIN_FAILURE", 
    "JoinBaseExternalUnitCtx", 
    "LOG_CURRENT_EXCEPTION", 
    "LeavePrbAction", 
    "PREBATTLE_ACTION_NAME", 
    "PREBATTLE_TYPE", 
    "PrbAction", 
    "SM_TYPE", 
    "StrongholdsWebApi", 
    "W2CSchema", 
    "_GetReserveParamsSchema", 
    "_StrongholdsJoinBattleSchema", 
    "_logger", 
    "absolute_import", 
    "actions", 
    "adisp_process", 
    "dependency", 
    "formatters", 
    "g_prbLoader", 
    "logging", 
    "long", 
    "messages", 
    "params_helper", 
    "partial", 
    "pushMessage", 
    "w2c", 
    "w2capi"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.strongholds.CreateBaseExternalUnitCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_CreateBaseExternalUnitCtx__rosterID", 
    "getRequestType", 
    "getRosterID"
  ], 
  "bases": [
    "gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.TimeoutCtx"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.strongholds.CreateBaseExternalUnitCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.strongholds.CreateBaseExternalUnitCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives

### web.web_client_api.strongholds.CreateBaseExternalUnitCtx.getRosterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.strongholds.CreateBaseExternalUnitCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Matchmaker and Matchmaking

### web.web_client_api.strongholds.Field

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "default", 
    "deprecated", 
    "hasType", 
    "hasValidator", 
    "required", 
    "type", 
    "validator"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.strongholds.Field.hasType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.strongholds.Field"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.strongholds.Field.hasValidator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.strongholds.Field"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.strongholds.IConnectionManager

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

### web.web_client_api.strongholds.IConnectionManager.areaID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.strongholds.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Networking and Protocols

### web.web_client_api.strongholds.IConnectionManager.availableHosts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.strongholds.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Networking and Protocols

### web.web_client_api.strongholds.IConnectionManager.checkClientServerVersions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientVersion, serverVersion)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.strongholds.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Networking and Protocols

### web.web_client_api.strongholds.IConnectionManager.connectionMethod

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.strongholds.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Networking and Protocols

### web.web_client_api.strongholds.IConnectionManager.databaseID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.strongholds.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Networking and Protocols

### web.web_client_api.strongholds.IConnectionManager.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.strongholds.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Networking and Protocols

### web.web_client_api.strongholds.IConnectionManager.initiateConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, password, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.strongholds.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Networking and Protocols

### web.web_client_api.strongholds.IConnectionManager.isAvailablePeriphery

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.strongholds.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Networking and Protocols

### web.web_client_api.strongholds.IConnectionManager.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.strongholds.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Networking and Protocols

### web.web_client_api.strongholds.IConnectionManager.isDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.strongholds.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Networking and Protocols

### web.web_client_api.strongholds.IConnectionManager.isStandalone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.strongholds.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Networking and Protocols

### web.web_client_api.strongholds.IConnectionManager.lastLoginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.strongholds.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Networking and Protocols

### web.web_client_api.strongholds.IConnectionManager.loginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.strongholds.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Networking and Protocols

### web.web_client_api.strongholds.IConnectionManager.peripheryID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.strongholds.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Networking and Protocols

### web.web_client_api.strongholds.IConnectionManager.peripheryRoutingGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.strongholds.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Networking and Protocols

### web.web_client_api.strongholds.IConnectionManager.serverUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.strongholds.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Networking and Protocols

### web.web_client_api.strongholds.IConnectionManager.serverUserNameShort

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.strongholds.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Networking and Protocols, Graphics and Rendering

### web.web_client_api.strongholds.IConnectionManager.setKickedFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.strongholds.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Networking and Protocols

### web.web_client_api.strongholds.IConnectionManager.setLastLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, email)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.strongholds.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Networking and Protocols

### web.web_client_api.strongholds.IConnectionManager.setPeripheryRoutingGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routingGroup, availableHosts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.strongholds.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Networking and Protocols

### web.web_client_api.strongholds.IConnectionManager.stopRetryConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.strongholds.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Networking and Protocols

### web.web_client_api.strongholds.IConnectionManager.url

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.strongholds.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Networking and Protocols

### web.web_client_api.strongholds.IItemsCache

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.strongholds.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.strongholds.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### web.web_client_api.strongholds.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.strongholds.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.strongholds.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.strongholds.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.strongholds.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.strongholds.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.strongholds.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.strongholds.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.strongholds.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.strongholds.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.strongholds.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.strongholds.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.strongholds.IReloginController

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

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.strongholds.IReloginController.doRelogin

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.strongholds.IReloginController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.strongholds.IReloginController.isActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.strongholds.IReloginController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables

### web.web_client_api.strongholds.JOIN_FAILURE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "ACCOUNT_LOCK", 
    "CANNOT_CREATE", 
    "COOLDOWN", 
    "EVENT_DISABLED", 
    "FORBIDDEN_IN_THIS_REGION", 
    "NOT_ENOUGH_VEHICLES", 
    "NOT_FOUND", 
    "PRIVACY", 
    "QUEUE_FAILURE", 
    "QUEUE_FORBIDDEN", 
    "QUEUE_FULL", 
    "TEAM_IS_FULL", 
    "TIME_OUT", 
    "WRONG_ACCOUNT_TYPE", 
    "WRONG_ARENA_STATE", 
    "WRONG_ARGS", 
    "WRONG_PERIPHERY_ID", 
    "WRONG_VEHICLE", 
    "WRONG_VEHICLE_LVL"
  ], 
  "bases": []
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.strongholds.JoinBaseExternalUnitCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_JoinBaseExternalUnitCtx__onErrorCallback", 
    "_JoinBaseExternalUnitCtx__unitMgrID", 
    "callErrorCallback", 
    "getID", 
    "getRequestType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.TimeoutCtx"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.strongholds.JoinBaseExternalUnitCtx.callErrorCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, errorData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.strongholds.JoinBaseExternalUnitCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.strongholds.JoinBaseExternalUnitCtx.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.strongholds.JoinBaseExternalUnitCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.strongholds.JoinBaseExternalUnitCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.strongholds.JoinBaseExternalUnitCtx"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives

### web.web_client_api.strongholds.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Logging and Diagnostics

### web.web_client_api.strongholds.LeavePrbAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ignoreConfirmation", 
    "isExit", 
    "parent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.strongholds.PREBATTLE_ACTION_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_LIGHT_SQUAD", 
    "COMP7_SQUAD", 
    "EPIC", 
    "EPIC_TRAINING_LIST", 
    "EVENT_BATTLE", 
    "EVENT_SQUAD", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "FUN_RANDOM_SQUAD", 
    "GRINCH", 
    "GRINCH_SQUAD", 
    "LAST_STAND", 
    "LAST_STAND_SQUAD", 
    "MAPBOX", 
    "MAPBOX_SQUAD", 
    "MAPS_TRAINING", 
    "PUBLICS_LIST", 
    "RANDOM", 
    "RANKED", 
    "SPEC_BATTLES_LIST", 
    "SQUAD", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "STRONGHOLDS_BATTLES_LIST", 
    "TOURNAMENT", 
    "TRAININGS_LIST", 
    "UNDEFINED", 
    "WINBACK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### web.web_client_api.strongholds.PREBATTLE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "CLUBS", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANY", 
    "CREATE_EX_FROM_SERVER", 
    "CREATE_EX_FROM_WEB", 
    "CREATE_FROM_CLIENT", 
    "CREATE_FROM_WEB", 
    "EPIC", 
    "EPIC_PREBATTLES", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXTERNAL_PREBATTLES", 
    "E_SPORT_COMMON", 
    "FALLOUT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "JOIN_EX", 
    "LAST_STAND", 
    "LEGACY_PREBATTLES", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NONE", 
    "RANGE", 
    "REMOVED", 
    "RTS", 
    "RTS_PREBATTLES", 
    "RTS_TRAINING", 
    "SQUAD", 
    "SQUAD_PREBATTLES", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "TOURNAMENT", 
    "TRAINING", 
    "TRAININGS", 
    "TRAINING_COMP7", 
    "TRANSFER_PREBATTLES", 
    "UNIT", 
    "UNIT_MGR_PREBATTLES"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### web.web_client_api.strongholds.PrbAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "accountsToInvite", 
    "actionName", 
    "extData", 
    "mmData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.strongholds.StrongholdsWebApi

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_StrongholdsWebApi__connectionMgr", 
    "_StrongholdsWebApi__itemsCache", 
    "getAvailablePeripheries", 
    "getHandlers", 
    "getReserveParams", 
    "handleBattleChosen", 
    "handleJoinBattle", 
    "handleLeaveMode", 
    "handleOpenList", 
    "w2c_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.strongholds.StrongholdsWebApi.getAvailablePeripheries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.strongholds.StrongholdsWebApi"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.strongholds.StrongholdsWebApi.getHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (api)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.strongholds.StrongholdsWebApi"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers

### web.web_client_api.strongholds.StrongholdsWebApi.getReserveParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.strongholds.StrongholdsWebApi"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.strongholds.StrongholdsWebApi.handleBattleChosen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.strongholds.StrongholdsWebApi"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### web.web_client_api.strongholds.StrongholdsWebApi.handleJoinBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.strongholds.StrongholdsWebApi"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### web.web_client_api.strongholds.StrongholdsWebApi.handleLeaveMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.strongholds.StrongholdsWebApi"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### web.web_client_api.strongholds.StrongholdsWebApi.handleOpenList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.strongholds.StrongholdsWebApi"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.strongholds.W2CSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema"
  ], 
  "bases": [
    "web.web_client_api.Schema"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.strongholds._GetReserveParamsSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "reserve_intCDs"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.strongholds._StrongholdsJoinBattleSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "periphery_id", 
    "unit_id"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### web.web_client_api.strongholds._logger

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Logging and Diagnostics

### web.web_client_api.strongholds.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Platform and System Integration

### web.web_client_api.strongholds.long

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

long(x=0) -> long
long(x, base=10) -> long

Convert a number or string to a long integer, or return 0L if no arguments
are given.  If x is floating point, the conversion truncates towards zero.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4L

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
  "attribute_names": [
    "bit_length", 
    "conjugate", 
    "denominator", 
    "imag", 
    "numerator", 
    "real"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text

### web.web_client_api.strongholds.long.bit_length

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

long.bit_length() -> int or long

Number of bits necessary to represent self in binary.
>>> bin(37L)
'0b100101'
>>> (37L).bit_length()
6

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.strongholds.long"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.strongholds.long.conjugate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Returns self, the complex conjugate of any long.

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.strongholds.long"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.strongholds.partial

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.strongholds.pushMessage

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.strongholds.w2c

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### web.web_client_api.strongholds.w2capi

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name=, key=, finiHandlerName=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

## Relationships

- web.web_client_api.strongholds._StrongholdsJoinBattleSchema - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.strongholds.PrbAction - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.strongholds.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.strongholds.W2CSchema - **INHERITS** -> web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.strongholds - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- web.web_client_api.strongholds.LeavePrbAction - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.strongholds.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- web.web_client_api.strongholds.IItemsCache - **DECLARES_PROPERTY** -> web.web_client_api.strongholds.IItemsCache.waitForSync (Runtime property descriptor)
- web.web_client_api.strongholds.IItemsCache - **DECLARES_PROPERTY** -> web.web_client_api.strongholds.IItemsCache.items (Runtime property descriptor)
- web.web_client_api.strongholds.IItemsCache - **DECLARES_PROPERTY** -> web.web_client_api.strongholds.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- web.web_client_api.strongholds.IItemsCache - **DECLARES_METHOD** -> web.web_client_api.strongholds.IItemsCache.update (Runtime class dictionary)
- web.web_client_api.strongholds.IItemsCache - **DECLARES_METHOD** -> web.web_client_api.strongholds.IItemsCache.fini (Runtime class dictionary)
- web.web_client_api.strongholds.IItemsCache - **DECLARES_METHOD** -> web.web_client_api.strongholds.IItemsCache.init (Runtime class dictionary)
- web.web_client_api.strongholds.IItemsCache - **DECLARES_METHOD** -> web.web_client_api.strongholds.IItemsCache.onDisconnected (Runtime class dictionary)
- web.web_client_api.strongholds.long - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.strongholds.long - **DECLARES_METHOD** -> web.web_client_api.strongholds.long.conjugate (Runtime class dictionary)
- web.web_client_api.strongholds.long - **DECLARES_METHOD** -> web.web_client_api.strongholds.long.bit_length (Runtime class dictionary)
- web.web_client_api.strongholds.IConnectionManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.strongholds.IConnectionManager - **DECLARES_METHOD** -> web.web_client_api.strongholds.IConnectionManager.initiateConnection (Runtime class dictionary)
- web.web_client_api.strongholds.IConnectionManager - **DECLARES_METHOD** -> web.web_client_api.strongholds.IConnectionManager.isConnected (Runtime class dictionary)
- web.web_client_api.strongholds.IConnectionManager - **DECLARES_PROPERTY** -> web.web_client_api.strongholds.IConnectionManager.serverUserName (Runtime property descriptor)
- web.web_client_api.strongholds.IConnectionManager - **DECLARES_METHOD** -> web.web_client_api.strongholds.IConnectionManager.setLastLogin (Runtime class dictionary)
- web.web_client_api.strongholds.IConnectionManager - **DECLARES_PROPERTY** -> web.web_client_api.strongholds.IConnectionManager.connectionMethod (Runtime property descriptor)
- web.web_client_api.strongholds.IConnectionManager - **DECLARES_METHOD** -> web.web_client_api.strongholds.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- web.web_client_api.strongholds.IConnectionManager - **DECLARES_PROPERTY** -> web.web_client_api.strongholds.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- web.web_client_api.strongholds.IConnectionManager - **DECLARES_PROPERTY** -> web.web_client_api.strongholds.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- web.web_client_api.strongholds.IConnectionManager - **DECLARES_METHOD** -> web.web_client_api.strongholds.IConnectionManager.isDisconnected (Runtime class dictionary)
- web.web_client_api.strongholds.IConnectionManager - **DECLARES_PROPERTY** -> web.web_client_api.strongholds.IConnectionManager.areaID (Runtime property descriptor)
- web.web_client_api.strongholds.IConnectionManager - **DECLARES_PROPERTY** -> web.web_client_api.strongholds.IConnectionManager.loginName (Runtime property descriptor)
- web.web_client_api.strongholds.IConnectionManager - **DECLARES_METHOD** -> web.web_client_api.strongholds.IConnectionManager.disconnect (Runtime class dictionary)
- web.web_client_api.strongholds.IConnectionManager - **DECLARES_METHOD** -> web.web_client_api.strongholds.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- web.web_client_api.strongholds.IConnectionManager - **DECLARES_PROPERTY** -> web.web_client_api.strongholds.IConnectionManager.url (Runtime property descriptor)
- web.web_client_api.strongholds.IConnectionManager - **DECLARES_METHOD** -> web.web_client_api.strongholds.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- web.web_client_api.strongholds.IConnectionManager - **DECLARES_PROPERTY** -> web.web_client_api.strongholds.IConnectionManager.lastLoginName (Runtime property descriptor)
- web.web_client_api.strongholds.IConnectionManager - **DECLARES_PROPERTY** -> web.web_client_api.strongholds.IConnectionManager.availableHosts (Runtime property descriptor)
- web.web_client_api.strongholds.IConnectionManager - **DECLARES_METHOD** -> web.web_client_api.strongholds.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- web.web_client_api.strongholds.IConnectionManager - **DECLARES_PROPERTY** -> web.web_client_api.strongholds.IConnectionManager.databaseID (Runtime property descriptor)
- web.web_client_api.strongholds.IConnectionManager - **DECLARES_METHOD** -> web.web_client_api.strongholds.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- web.web_client_api.strongholds.IConnectionManager - **DECLARES_PROPERTY** -> web.web_client_api.strongholds.IConnectionManager.peripheryID (Runtime property descriptor)
- web.web_client_api.strongholds.IConnectionManager - **DECLARES_METHOD** -> web.web_client_api.strongholds.IConnectionManager.isStandalone (Runtime class dictionary)
- web.web_client_api.strongholds - **IMPORTS** -> gui.shared.actions (Runtime module namespace reference)
- web.web_client_api.strongholds - **IMPORTS** -> logging (Runtime module namespace reference)
- web.web_client_api.strongholds.Field - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.strongholds.Field - **DECLARES_METHOD** -> web.web_client_api.strongholds.Field.hasType (Runtime class dictionary)
- web.web_client_api.strongholds.Field - **DECLARES_METHOD** -> web.web_client_api.strongholds.Field.hasValidator (Runtime class dictionary)
- web.web_client_api.strongholds - **IMPORTS** -> gui.shared.items_parameters.params_helper (Runtime module namespace reference)
- web.web_client_api.strongholds._GetReserveParamsSchema - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.strongholds - **IMPORTS** -> gui.prb_control.formatters.messages (Runtime module namespace reference)
- web.web_client_api.strongholds.CreateBaseExternalUnitCtx - **INHERITS** -> gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.TimeoutCtx (Runtime class __bases__)
- web.web_client_api.strongholds.CreateBaseExternalUnitCtx - **DECLARES_METHOD** -> web.web_client_api.strongholds.CreateBaseExternalUnitCtx.getRequestType (Runtime class dictionary)
- web.web_client_api.strongholds.CreateBaseExternalUnitCtx - **DECLARES_METHOD** -> web.web_client_api.strongholds.CreateBaseExternalUnitCtx.getRosterID (Runtime class dictionary)
- web.web_client_api.strongholds - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- web.web_client_api.strongholds.IReloginController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- web.web_client_api.strongholds.IReloginController - **DECLARES_METHOD** -> web.web_client_api.strongholds.IReloginController.doRelogin (Runtime class dictionary)
- web.web_client_api.strongholds.IReloginController - **DECLARES_PROPERTY** -> web.web_client_api.strongholds.IReloginController.isActive (Runtime property descriptor)
- web.web_client_api.strongholds.JoinBaseExternalUnitCtx - **INHERITS** -> gui.prb_control.entities.base.external_battle_unit.base_external_battle_ctx.TimeoutCtx (Runtime class __bases__)
- web.web_client_api.strongholds.JoinBaseExternalUnitCtx - **DECLARES_METHOD** -> web.web_client_api.strongholds.JoinBaseExternalUnitCtx.getRequestType (Runtime class dictionary)
- web.web_client_api.strongholds.JoinBaseExternalUnitCtx - **DECLARES_METHOD** -> web.web_client_api.strongholds.JoinBaseExternalUnitCtx.callErrorCallback (Runtime class dictionary)
- web.web_client_api.strongholds.JoinBaseExternalUnitCtx - **DECLARES_METHOD** -> web.web_client_api.strongholds.JoinBaseExternalUnitCtx.getID (Runtime class dictionary)
- web.web_client_api.strongholds.StrongholdsWebApi - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.strongholds.StrongholdsWebApi - **DECLARES_METHOD** -> web.web_client_api.strongholds.StrongholdsWebApi.handleBattleChosen (Runtime class dictionary)
- web.web_client_api.strongholds.StrongholdsWebApi - **DECLARES_METHOD** -> web.web_client_api.strongholds.StrongholdsWebApi.handleLeaveMode (Runtime class dictionary)
- web.web_client_api.strongholds.StrongholdsWebApi - **DECLARES_METHOD** -> web.web_client_api.strongholds.StrongholdsWebApi.getAvailablePeripheries (Runtime class dictionary)
- web.web_client_api.strongholds.StrongholdsWebApi - **DECLARES_METHOD** -> web.web_client_api.strongholds.StrongholdsWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.strongholds.StrongholdsWebApi - **DECLARES_METHOD** -> web.web_client_api.strongholds.StrongholdsWebApi.handleJoinBattle (Runtime class dictionary)
- web.web_client_api.strongholds.StrongholdsWebApi - **DECLARES_METHOD** -> web.web_client_api.strongholds.StrongholdsWebApi.handleOpenList (Runtime class dictionary)
- web.web_client_api.strongholds.StrongholdsWebApi - **DECLARES_METHOD** -> web.web_client_api.strongholds.StrongholdsWebApi.getReserveParams (Runtime class dictionary)
- web.web_client_api.strongholds - **IMPORTS** -> gui.shared.items_parameters.formatters (Runtime module namespace reference)
- web.web_client_api.strongholds - **IMPORTS** -> gui.DialogsInterface (Runtime module namespace reference)
- web.web_client_api.strongholds.PREBATTLE_ACTION_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)