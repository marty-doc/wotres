# gui.wgcg.states

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.wgcg.states
- **Objects:** 179
- **Updated:** 2026-12-02 11:17:59

## Objects

### gui.wgcg.states

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/wgcg/states.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "AUTH_TOKEN_REQUEST_TIMEOUT", 
    "AccessTokenData", 
    "AccountClanLimits", 
    "AvailableState", 
    "BigWorld", 
    "CONST_CONTAINER", 
    "DefaultAccountClanLimits", 
    "DisabledState", 
    "IConnectionManager", 
    "ILobbyContext", 
    "LOGIN_STATE", 
    "LOG_DEBUG", 
    "LOG_WARNING", 
    "LogInCtx", 
    "LogOutCtx", 
    "PingCtx", 
    "ReprInjector", 
    "ResponseCodes", 
    "RoamingState", 
    "UnavailableState", 
    "UndefinedState", 
    "WebControllerStates", 
    "WebRequestDataType", 
    "WgcgRequestResponse", 
    "_PING_BACK_OFF_EXP_RANDOM_FACTOR", 
    "_PING_BACK_OFF_MAX_DELAY", 
    "_PING_BACK_OFF_MIN_DELAY", 
    "_PING_BACK_OFF_MODIFIER", 
    "_RELOGIN_CODES", 
    "_State", 
    "_WebState", 
    "adisp_async", 
    "adisp_process", 
    "backoff", 
    "dependency", 
    "g_webFactory", 
    "getClientLanguage", 
    "getPlayerDatabaseID", 
    "namedtuple", 
    "partial", 
    "time_utils"
  ]
}

**Additional Topics:** User Interface

### gui.wgcg.states.AUTH_TOKEN_REQUEST_TIMEOUT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

35.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Security and Validation

### gui.wgcg.states.AccessTokenData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

AccessTokenData(accessToken, expiresAt)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "accessToken", 
    "expiresAt"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface

### gui.wgcg.states.AccessTokenData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.AccessTokenData"
}

**Additional Topics:** User Interface

### gui.wgcg.states.AccessTokenData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new AccessTokenData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.AccessTokenData"
}

**Additional Topics:** User Interface

### gui.wgcg.states.AccessTokenData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new AccessTokenData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.AccessTokenData"
}

**Additional Topics:** User Interface

### gui.wgcg.states.AccessTokenData.accessToken

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.states.AccessTokenData"
}

**Additional Topics:** User Interface

### gui.wgcg.states.AccessTokenData.expiresAt

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.states.AccessTokenData"
}

**Additional Topics:** User Interface

### gui.wgcg.states.AccountClanLimits

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_AccountClanLimits__checkPermissions", 
    "canAcceptApplication", 
    "canAcceptInvite", 
    "canDeclineApplication", 
    "canDeclineInvite", 
    "canHandleClanInvites", 
    "canRevokeApplication", 
    "canRevokeInvite", 
    "canSearchClans", 
    "canSeeTreasury", 
    "canSendApplication", 
    "canSendInvite"
  ], 
  "bases": [
    "gui.clans.restrictions.BaseAccountClanLimits"
  ]
}

**Additional Topics:** Clans and Team Play, User Interface

### gui.wgcg.states.AccountClanLimits._AccountClanLimits__checkPermissions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.AccountClanLimits"
}

**Additional Topics:** Clans and Team Play, User Interface, Missions and Objectives, Security and Validation

### gui.wgcg.states.AccountClanLimits.canAcceptApplication

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clan)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.AccountClanLimits"
}

**Additional Topics:** Clans and Team Play, User Interface

### gui.wgcg.states.AccountClanLimits.canAcceptInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clan)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.AccountClanLimits"
}

**Additional Topics:** Clans and Team Play, User Interface, Social Features and Communication

### gui.wgcg.states.AccountClanLimits.canDeclineApplication

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clan)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.AccountClanLimits"
}

**Additional Topics:** Clans and Team Play, User Interface

### gui.wgcg.states.AccountClanLimits.canDeclineInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clan)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.AccountClanLimits"
}

**Additional Topics:** Clans and Team Play, User Interface, Social Features and Communication

### gui.wgcg.states.AccountClanLimits.canHandleClanInvites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clan)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.AccountClanLimits"
}

**Additional Topics:** Clans and Team Play, User Interface, Social Features and Communication

### gui.wgcg.states.AccountClanLimits.canRevokeApplication

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clan)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.AccountClanLimits"
}

**Additional Topics:** Clans and Team Play, User Interface

### gui.wgcg.states.AccountClanLimits.canRevokeInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clan)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.AccountClanLimits"
}

**Additional Topics:** Clans and Team Play, User Interface, Social Features and Communication

### gui.wgcg.states.AccountClanLimits.canSearchClans

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pattern)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.AccountClanLimits"
}

**Additional Topics:** Clans and Team Play, User Interface

### gui.wgcg.states.AccountClanLimits.canSeeTreasury

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clan)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.AccountClanLimits"
}

**Additional Topics:** Clans and Team Play, User Interface

### gui.wgcg.states.AccountClanLimits.canSendApplication

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clan)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.AccountClanLimits"
}

**Additional Topics:** Clans and Team Play, User Interface

### gui.wgcg.states.AccountClanLimits.canSendInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clan)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.AccountClanLimits"
}

**Additional Topics:** Clans and Team Play, User Interface, Social Features and Communication

### gui.wgcg.states.AvailableState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_AvailableState__doLogOut", 
    "_AvailableState__doLogin", 
    "_AvailableState__processWaitingRequests", 
    "_getNextState", 
    "_sendRequest", 
    "clanSync", 
    "getAccessTokenData", 
    "getLimits", 
    "init", 
    "isAvailable", 
    "isLoggedOn", 
    "login", 
    "loginAsync", 
    "logout"
  ], 
  "bases": [
    "gui.wgcg.states._WebState"
  ]
}

**Additional Topics:** User Interface

### gui.wgcg.states.AvailableState._AvailableState__doLogOut

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.AvailableState"
}

**Additional Topics:** User Interface

### gui.wgcg.states.AvailableState._AvailableState__doLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.AvailableState"
}

**Additional Topics:** User Interface

### gui.wgcg.states.AvailableState._AvailableState__processWaitingRequests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.AvailableState"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.wgcg.states.AvailableState._getNextState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.AvailableState"
}

**Additional Topics:** User Interface

### gui.wgcg.states.AvailableState._sendRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.AvailableState"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.wgcg.states.AvailableState.clanSync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.AvailableState"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, User Interface

### gui.wgcg.states.AvailableState.getAccessTokenData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.AvailableState"
}

**Additional Topics:** User Interface

### gui.wgcg.states.AvailableState.getLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, profile)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.AvailableState"
}

**Additional Topics:** User Interface

### gui.wgcg.states.AvailableState.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.AvailableState"
}

**Additional Topics:** User Interface

### gui.wgcg.states.AvailableState.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.AvailableState"
}

**Additional Topics:** User Interface

### gui.wgcg.states.AvailableState.isLoggedOn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.AvailableState"
}

**Additional Topics:** User Interface

### gui.wgcg.states.AvailableState.login

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.AvailableState"
}

**Additional Topics:** User Interface

### gui.wgcg.states.AvailableState.loginAsync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.AvailableState"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.wgcg.states.AvailableState.logout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.AvailableState"
}

**Additional Topics:** User Interface

### gui.wgcg.states.CONST_CONTAINER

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

**Additional Topics:** User Interface

### gui.wgcg.states.CONST_CONTAINER.ALL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.CONST_CONTAINER"
}

**Additional Topics:** User Interface

### gui.wgcg.states.CONST_CONTAINER._CONST_CONTAINER__doInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.CONST_CONTAINER"
}

**Additional Topics:** User Interface

### gui.wgcg.states.CONST_CONTAINER.getIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.CONST_CONTAINER"
}

**Additional Topics:** User Interface

### gui.wgcg.states.CONST_CONTAINER.getKeyByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.CONST_CONTAINER"
}

**Additional Topics:** User Interface

### gui.wgcg.states.CONST_CONTAINER.hasKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.CONST_CONTAINER"
}

**Additional Topics:** User Interface

### gui.wgcg.states.CONST_CONTAINER.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.CONST_CONTAINER"
}

**Additional Topics:** User Interface

### gui.wgcg.states.DefaultAccountClanLimits

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.clans.restrictions.BaseAccountClanLimits"
  ]
}

**Additional Topics:** Clans and Team Play, User Interface

### gui.wgcg.states.DisabledState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getNextState"
  ], 
  "bases": [
    "gui.wgcg.states._State"
  ]
}

**Additional Topics:** User Interface

### gui.wgcg.states.DisabledState._getNextState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.DisabledState"
}

**Additional Topics:** User Interface

### gui.wgcg.states.IConnectionManager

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

**Additional Topics:** User Interface, Networking and Protocols

### gui.wgcg.states.IConnectionManager.areaID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.states.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.wgcg.states.IConnectionManager.availableHosts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.states.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.wgcg.states.IConnectionManager.checkClientServerVersions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientVersion, serverVersion)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, User Interface, Networking and Protocols

### gui.wgcg.states.IConnectionManager.connectionMethod

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.states.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.wgcg.states.IConnectionManager.databaseID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.states.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.wgcg.states.IConnectionManager.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.wgcg.states.IConnectionManager.initiateConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, password, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.wgcg.states.IConnectionManager.isAvailablePeriphery

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.wgcg.states.IConnectionManager.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.wgcg.states.IConnectionManager.isDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.wgcg.states.IConnectionManager.isStandalone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.wgcg.states.IConnectionManager.lastLoginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.states.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.wgcg.states.IConnectionManager.loginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.states.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.wgcg.states.IConnectionManager.peripheryID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.states.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.wgcg.states.IConnectionManager.peripheryRoutingGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.states.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.wgcg.states.IConnectionManager.serverUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.states.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, User Interface, Networking and Protocols

### gui.wgcg.states.IConnectionManager.serverUserNameShort

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.states.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, User Interface, Networking and Protocols, Graphics and Rendering

### gui.wgcg.states.IConnectionManager.setKickedFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, User Interface, Networking and Protocols

### gui.wgcg.states.IConnectionManager.setLastLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, email)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.wgcg.states.IConnectionManager.setPeripheryRoutingGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routingGroup, availableHosts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.wgcg.states.IConnectionManager.stopRetryConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.wgcg.states.IConnectionManager.url

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.states.IConnectionManager"
}

**Additional Topics:** User Interface, Networking and Protocols

### gui.wgcg.states.ILobbyContext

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

### gui.wgcg.states.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.states.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.states.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.states.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.states.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.states.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.states.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.states.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.states.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.states.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.wgcg.states.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.wgcg.states.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, User Interface, Localization and Text

### gui.wgcg.states.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.wgcg.states.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.states.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.states.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.states.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.states.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.states.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.wgcg.states.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.states.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.states.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.states.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.states.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.states.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.states.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.wgcg.states.ILobbyContext"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.wgcg.states.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.states.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.states.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.states.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.states.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.wgcg.states.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.states.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.wgcg.states.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.wgcg.states.LOGIN_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "LOGGED_OFF", 
    "LOGGED_ON", 
    "LOGGING_IN", 
    "canDoLogin"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface

### gui.wgcg.states.LOGIN_STATE.canDoLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.LOGIN_STATE"
}

**Additional Topics:** User Interface

### gui.wgcg.states.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.wgcg.states.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.wgcg.states.LogInCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "getRequestType", 
    "getTokenID", 
    "getUserDatabaseID", 
    "isJwt"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

**Additional Topics:** User Interface

### gui.wgcg.states.LogInCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.LogInCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.wgcg.states.LogInCtx.getTokenID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.LogInCtx"
}

**Additional Topics:** User Interface

### gui.wgcg.states.LogInCtx.getUserDatabaseID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.LogInCtx"
}

**Additional Topics:** User Interface

### gui.wgcg.states.LogInCtx.isJwt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.LogInCtx"
}

**Additional Topics:** User Interface

### gui.wgcg.states.LogOutCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getRequestType"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

**Additional Topics:** User Interface

### gui.wgcg.states.LogOutCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.LogOutCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.wgcg.states.PingCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getRequestType", 
    "isCaching"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

**Additional Topics:** User Interface

### gui.wgcg.states.PingCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.PingCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.wgcg.states.PingCtx.isCaching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.PingCtx"
}

**Additional Topics:** User Interface

### gui.wgcg.states.ReprInjector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "simple", 
    "withParent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.wgcg.states.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.ReprInjector"
}

**Additional Topics:** User Interface

### gui.wgcg.states.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.ReprInjector"
}

**Additional Topics:** User Interface

### gui.wgcg.states.ResponseCodes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "ACCOUNT_ALREADY_APPLIED", 
    "ACCOUNT_ALREADY_INVITED", 
    "ACCOUNT_ALREADY_IN_CLAN", 
    "ACCOUNT_BANNED", 
    "ACCOUNT_DOES_NOT_MEET_REQUIREMENTS", 
    "ACCOUNT_IN_COOLDOWN", 
    "ACCOUNT_IN_TRANSACTION", 
    "ACCOUNT_NOT_IN_CLAN", 
    "APPLICATION_DOES_NOT_EXIST", 
    "APPLICATION_IS_NOT_ACTIVE", 
    "AUTHENTIFICATION_ERROR", 
    "BAD_REQUEST", 
    "CLAN_ALREADY_DISBANDED", 
    "CLAN_DOES_NOT_EXIST", 
    "CLAN_IN_TRANSACTION", 
    "CLAN_IS_DISBANDED", 
    "CLAN_IS_FULL", 
    "CLAN_IS_NOT_ACTIVE", 
    "EXPORTER_DISABLED", 
    "EXPORTER_ERROR", 
    "GLOBAL_MAP_DISABLED", 
    "GLOBAL_MAP_ERROR", 
    "INVITE_DOES_NOT_EXIST", 
    "INVITE_IS_NOT_ACTIVE", 
    "NO_ERRORS", 
    "PERMISSION_DENIED", 
    "RATINGS_NOT_FOUND", 
    "RECRUITING_POLICY_MISMATCH", 
    "SPA_DISABLED", 
    "SPA_ERROR", 
    "STRONGHOLD_NOT_FOUND", 
    "TOO_MANY_APPLICATIONS", 
    "TOO_MANY_INVITES", 
    "UNKNOWN_ACCOUNT", 
    "UNKNOWN_ERROR", 
    "W2GT_ERROR", 
    "WGCCBE_DISABLED", 
    "WGCCBE_ERROR", 
    "WGCCFE_DISABLED", 
    "WGCCFE_ERROR", 
    "WGCG_ERROR", 
    "WGRS_DISABLED", 
    "WGRS_ERROR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.wgcg.states.RoamingState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getNextState"
  ], 
  "bases": [
    "gui.wgcg.states._State"
  ]
}

**Additional Topics:** User Interface

### gui.wgcg.states.RoamingState._getNextState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.RoamingState"
}

**Additional Topics:** User Interface

### gui.wgcg.states.UnavailableState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_cancelPingCB", 
    "_ping", 
    "_schedulePingCB", 
    "_sendRequest", 
    "fini", 
    "invalidate"
  ], 
  "bases": [
    "gui.wgcg.states._WebState"
  ]
}

**Additional Topics:** User Interface

### gui.wgcg.states.UnavailableState._cancelPingCB

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.UnavailableState"
}

**Additional Topics:** User Interface

### gui.wgcg.states.UnavailableState._ping

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.UnavailableState"
}

**Additional Topics:** User Interface

### gui.wgcg.states.UnavailableState._schedulePingCB

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.UnavailableState"
}

**Additional Topics:** User Interface, Timers and Scheduling

### gui.wgcg.states.UnavailableState._sendRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.UnavailableState"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.wgcg.states.UnavailableState.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.UnavailableState"
}

**Additional Topics:** User Interface

### gui.wgcg.states.UnavailableState.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.UnavailableState"
}

**Additional Topics:** User Interface, Security and Validation

### gui.wgcg.states.UndefinedState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getNextState"
  ], 
  "bases": [
    "gui.wgcg.states._State"
  ]
}

**Additional Topics:** User Interface

### gui.wgcg.states.UndefinedState._getNextState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.UndefinedState"
}

**Additional Topics:** User Interface

### gui.wgcg.states.WebControllerStates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_AVAILABLE", 
    "STATE_DISABLED", 
    "STATE_NOT_DEFINED", 
    "STATE_ROAMING", 
    "STATE_UNAVAILABLE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### gui.wgcg.states.WebRequestDataType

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

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.wgcg.states.WgcgRequestResponse

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "clone", 
    "getCode", 
    "getDataByKey", 
    "getHeaderByKey", 
    "isSuccess", 
    "mergeData"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.Response"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.wgcg.states.WgcgRequestResponse.clone

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.WgcgRequestResponse"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.wgcg.states.WgcgRequestResponse.getCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.WgcgRequestResponse"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.wgcg.states.WgcgRequestResponse.getDataByKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.WgcgRequestResponse"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.wgcg.states.WgcgRequestResponse.getHeaderByKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.WgcgRequestResponse"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.wgcg.states.WgcgRequestResponse.isSuccess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.WgcgRequestResponse"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.wgcg.states.WgcgRequestResponse.mergeData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states.WgcgRequestResponse"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.wgcg.states._PING_BACK_OFF_EXP_RANDOM_FACTOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.wgcg.states._PING_BACK_OFF_MAX_DELAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1200

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Timers and Scheduling

### gui.wgcg.states._PING_BACK_OFF_MIN_DELAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

60

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Timers and Scheduling

### gui.wgcg.states._PING_BACK_OFF_MODIFIER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

30

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.wgcg.states._State

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "_changeState", 
    "_getNextState", 
    "_makeErrorResponse", 
    "compare", 
    "connectionMgr", 
    "fini", 
    "getAccessTokenData", 
    "getLimits", 
    "getStateID", 
    "getWebRequester", 
    "init", 
    "invalidate", 
    "isAvailable", 
    "isLoggedOn", 
    "lobbyContext", 
    "login", 
    "loginAsync", 
    "logout", 
    "sendRequest", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.wgcg.states._State._changeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states._State"
}

**Additional Topics:** User Interface

### gui.wgcg.states._State._getNextState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states._State"
}

**Additional Topics:** User Interface

### gui.wgcg.states._State._makeErrorResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states._State"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.wgcg.states._State.compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states._State"
}

**Additional Topics:** User Interface

### gui.wgcg.states._State.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states._State"
}

**Additional Topics:** User Interface

### gui.wgcg.states._State.getAccessTokenData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states._State"
}

**Additional Topics:** User Interface

### gui.wgcg.states._State.getLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, profile)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states._State"
}

**Additional Topics:** User Interface

### gui.wgcg.states._State.getStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states._State"
}

**Additional Topics:** User Interface

### gui.wgcg.states._State.getWebRequester

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states._State"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.wgcg.states._State.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states._State"
}

**Additional Topics:** User Interface

### gui.wgcg.states._State.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states._State"
}

**Additional Topics:** User Interface, Security and Validation

### gui.wgcg.states._State.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states._State"
}

**Additional Topics:** User Interface

### gui.wgcg.states._State.isLoggedOn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states._State"
}

**Additional Topics:** User Interface

### gui.wgcg.states._State.login

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states._State"
}

**Additional Topics:** User Interface

### gui.wgcg.states._State.loginAsync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states._State"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.wgcg.states._State.logout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states._State"
}

**Additional Topics:** User Interface

### gui.wgcg.states._State.sendRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states._State"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.wgcg.states._State.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states._State"
}

**Additional Topics:** User Interface

### gui.wgcg.states._WebState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_sendRequest", 
    "compare", 
    "fini", 
    "getGateUrl", 
    "getWebRequester", 
    "init", 
    "sendRequest"
  ], 
  "bases": [
    "gui.wgcg.states._State"
  ]
}

**Additional Topics:** User Interface

### gui.wgcg.states._WebState._sendRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states._WebState"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.wgcg.states._WebState.compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states._WebState"
}

**Additional Topics:** User Interface

### gui.wgcg.states._WebState.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states._WebState"
}

**Additional Topics:** User Interface

### gui.wgcg.states._WebState.getGateUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states._WebState"
}

**Additional Topics:** User Interface

### gui.wgcg.states._WebState.getWebRequester

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states._WebState"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.wgcg.states._WebState.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states._WebState"
}

**Additional Topics:** User Interface

### gui.wgcg.states._WebState.sendRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.wgcg.states._WebState"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.wgcg.states.adisp_async

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.wgcg.states.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.wgcg.states.g_webFactory

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.wgcg.factory.WebFactory"
}

**Additional Topics:** User Interface

### gui.wgcg.states.getClientLanguage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text

### gui.wgcg.states.getPlayerDatabaseID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.wgcg.states.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.wgcg.states.partial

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

**Additional Topics:** User Interface

## Relationships

- gui.wgcg.states.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.wgcg.states - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.wgcg.states._WebState - **INHERITS** -> gui.wgcg.states._State (Runtime class __bases__)
- gui.wgcg.states._WebState - **DECLARES_METHOD** -> gui.wgcg.states._WebState.compare (Runtime class dictionary)
- gui.wgcg.states._WebState - **DECLARES_METHOD** -> gui.wgcg.states._WebState.getWebRequester (Runtime class dictionary)
- gui.wgcg.states._WebState - **DECLARES_METHOD** -> gui.wgcg.states._WebState.fini (Runtime class dictionary)
- gui.wgcg.states._WebState - **DECLARES_METHOD** -> gui.wgcg.states._WebState.init (Runtime class dictionary)
- gui.wgcg.states._WebState - **DECLARES_METHOD** -> gui.wgcg.states._WebState._sendRequest (Runtime class dictionary)
- gui.wgcg.states._WebState - **DECLARES_METHOD** -> gui.wgcg.states._WebState.getGateUrl (Runtime class dictionary)
- gui.wgcg.states._WebState - **DECLARES_METHOD** -> gui.wgcg.states._WebState.sendRequest (Runtime class dictionary)
- gui.wgcg.states.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.wgcg.states.ReprInjector - **DECLARES_METHOD** -> gui.wgcg.states.ReprInjector.simple (Runtime class dictionary)
- gui.wgcg.states.ReprInjector - **DECLARES_METHOD** -> gui.wgcg.states.ReprInjector.withParent (Runtime class dictionary)
- gui.wgcg.states - **IMPORTS** -> gui.shared.utils.backoff (Runtime module namespace reference)
- gui.wgcg.states.PingCtx - **INHERITS** -> gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.wgcg.states.PingCtx - **DECLARES_METHOD** -> gui.wgcg.states.PingCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.states.PingCtx - **DECLARES_METHOD** -> gui.wgcg.states.PingCtx.isCaching (Runtime class dictionary)
- gui.wgcg.states.AccountClanLimits - **INHERITS** -> gui.clans.restrictions.BaseAccountClanLimits (Runtime class __bases__)
- gui.wgcg.states.AccountClanLimits - **DECLARES_METHOD** -> gui.wgcg.states.AccountClanLimits.canSeeTreasury (Runtime class dictionary)
- gui.wgcg.states.AccountClanLimits - **DECLARES_METHOD** -> gui.wgcg.states.AccountClanLimits.canHandleClanInvites (Runtime class dictionary)
- gui.wgcg.states.AccountClanLimits - **DECLARES_METHOD** -> gui.wgcg.states.AccountClanLimits.canSendApplication (Runtime class dictionary)
- gui.wgcg.states.AccountClanLimits - **DECLARES_METHOD** -> gui.wgcg.states.AccountClanLimits.canSearchClans (Runtime class dictionary)
- gui.wgcg.states.AccountClanLimits - **DECLARES_METHOD** -> gui.wgcg.states.AccountClanLimits.canRevokeInvite (Runtime class dictionary)
- gui.wgcg.states.AccountClanLimits - **DECLARES_METHOD** -> gui.wgcg.states.AccountClanLimits.canRevokeApplication (Runtime class dictionary)
- gui.wgcg.states.AccountClanLimits - **DECLARES_METHOD** -> gui.wgcg.states.AccountClanLimits.canDeclineApplication (Runtime class dictionary)
- gui.wgcg.states.AccountClanLimits - **DECLARES_METHOD** -> gui.wgcg.states.AccountClanLimits.canDeclineInvite (Runtime class dictionary)
- gui.wgcg.states.AccountClanLimits - **DECLARES_METHOD** -> gui.wgcg.states.AccountClanLimits.canAcceptApplication (Runtime class dictionary)
- gui.wgcg.states.AccountClanLimits - **DECLARES_METHOD** -> gui.wgcg.states.AccountClanLimits.canAcceptInvite (Runtime class dictionary)
- gui.wgcg.states.AccountClanLimits - **DECLARES_METHOD** -> gui.wgcg.states.AccountClanLimits._AccountClanLimits__checkPermissions (Runtime class dictionary)
- gui.wgcg.states.AccountClanLimits - **DECLARES_METHOD** -> gui.wgcg.states.AccountClanLimits.canSendInvite (Runtime class dictionary)
- gui.wgcg.states.DisabledState - **INHERITS** -> gui.wgcg.states._State (Runtime class __bases__)
- gui.wgcg.states.DisabledState - **DECLARES_METHOD** -> gui.wgcg.states.DisabledState._getNextState (Runtime class dictionary)
- gui.wgcg.states.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.wgcg.states.ILobbyContext - **DECLARES_METHOD** -> gui.wgcg.states.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.wgcg.states.ILobbyContext - **DECLARES_METHOD** -> gui.wgcg.states.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.wgcg.states.ILobbyContext - **DECLARES_METHOD** -> gui.wgcg.states.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.wgcg.states.ILobbyContext - **DECLARES_METHOD** -> gui.wgcg.states.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.wgcg.states.ILobbyContext - **DECLARES_METHOD** -> gui.wgcg.states.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.wgcg.states.ILobbyContext - **DECLARES_METHOD** -> gui.wgcg.states.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.wgcg.states.ILobbyContext - **DECLARES_PROPERTY** -> gui.wgcg.states.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.wgcg.states.ILobbyContext - **DECLARES_METHOD** -> gui.wgcg.states.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.wgcg.states.ILobbyContext - **DECLARES_METHOD** -> gui.wgcg.states.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.wgcg.states.ILobbyContext - **DECLARES_METHOD** -> gui.wgcg.states.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.wgcg.states.ILobbyContext - **DECLARES_METHOD** -> gui.wgcg.states.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.wgcg.states.ILobbyContext - **DECLARES_METHOD** -> gui.wgcg.states.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.wgcg.states.ILobbyContext - **DECLARES_METHOD** -> gui.wgcg.states.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.wgcg.states.ILobbyContext - **DECLARES_METHOD** -> gui.wgcg.states.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.wgcg.states.ILobbyContext - **DECLARES_METHOD** -> gui.wgcg.states.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.wgcg.states.ILobbyContext - **DECLARES_METHOD** -> gui.wgcg.states.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.wgcg.states.ILobbyContext - **DECLARES_METHOD** -> gui.wgcg.states.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.wgcg.states.ILobbyContext - **DECLARES_METHOD** -> gui.wgcg.states.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.wgcg.states.ILobbyContext - **DECLARES_METHOD** -> gui.wgcg.states.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.wgcg.states.ILobbyContext - **DECLARES_METHOD** -> gui.wgcg.states.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.wgcg.states.ILobbyContext - **DECLARES_METHOD** -> gui.wgcg.states.ILobbyContext.update (Runtime class dictionary)
- gui.wgcg.states.ILobbyContext - **DECLARES_METHOD** -> gui.wgcg.states.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.wgcg.states.ILobbyContext - **DECLARES_METHOD** -> gui.wgcg.states.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.wgcg.states.ILobbyContext - **DECLARES_METHOD** -> gui.wgcg.states.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.wgcg.states.ILobbyContext - **DECLARES_METHOD** -> gui.wgcg.states.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.wgcg.states.ILobbyContext - **DECLARES_METHOD** -> gui.wgcg.states.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.wgcg.states.ILobbyContext - **DECLARES_METHOD** -> gui.wgcg.states.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.wgcg.states.ILobbyContext - **DECLARES_METHOD** -> gui.wgcg.states.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.wgcg.states.ILobbyContext - **DECLARES_METHOD** -> gui.wgcg.states.ILobbyContext.clear (Runtime class dictionary)
- gui.wgcg.states.ILobbyContext - **DECLARES_METHOD** -> gui.wgcg.states.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.wgcg.states.ILobbyContext - **DECLARES_METHOD** -> gui.wgcg.states.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.wgcg.states.ILobbyContext - **DECLARES_PROPERTY** -> gui.wgcg.states.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.wgcg.states.ILobbyContext - **DECLARES_METHOD** -> gui.wgcg.states.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.wgcg.states.RoamingState - **INHERITS** -> gui.wgcg.states._State (Runtime class __bases__)
- gui.wgcg.states.RoamingState - **DECLARES_METHOD** -> gui.wgcg.states.RoamingState._getNextState (Runtime class dictionary)
- gui.wgcg.states.LogInCtx - **INHERITS** -> gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.wgcg.states.LogInCtx - **DECLARES_METHOD** -> gui.wgcg.states.LogInCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.states.LogInCtx - **DECLARES_METHOD** -> gui.wgcg.states.LogInCtx.getUserDatabaseID (Runtime class dictionary)
- gui.wgcg.states.LogInCtx - **DECLARES_METHOD** -> gui.wgcg.states.LogInCtx.isJwt (Runtime class dictionary)
- gui.wgcg.states.LogInCtx - **DECLARES_METHOD** -> gui.wgcg.states.LogInCtx.getTokenID (Runtime class dictionary)
- gui.wgcg.states.IConnectionManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.wgcg.states.IConnectionManager - **DECLARES_METHOD** -> gui.wgcg.states.IConnectionManager.initiateConnection (Runtime class dictionary)
- gui.wgcg.states.IConnectionManager - **DECLARES_METHOD** -> gui.wgcg.states.IConnectionManager.isConnected (Runtime class dictionary)
- gui.wgcg.states.IConnectionManager - **DECLARES_PROPERTY** -> gui.wgcg.states.IConnectionManager.serverUserName (Runtime property descriptor)
- gui.wgcg.states.IConnectionManager - **DECLARES_METHOD** -> gui.wgcg.states.IConnectionManager.setLastLogin (Runtime class dictionary)
- gui.wgcg.states.IConnectionManager - **DECLARES_PROPERTY** -> gui.wgcg.states.IConnectionManager.connectionMethod (Runtime property descriptor)
- gui.wgcg.states.IConnectionManager - **DECLARES_METHOD** -> gui.wgcg.states.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- gui.wgcg.states.IConnectionManager - **DECLARES_PROPERTY** -> gui.wgcg.states.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- gui.wgcg.states.IConnectionManager - **DECLARES_PROPERTY** -> gui.wgcg.states.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- gui.wgcg.states.IConnectionManager - **DECLARES_METHOD** -> gui.wgcg.states.IConnectionManager.isDisconnected (Runtime class dictionary)
- gui.wgcg.states.IConnectionManager - **DECLARES_PROPERTY** -> gui.wgcg.states.IConnectionManager.areaID (Runtime property descriptor)
- gui.wgcg.states.IConnectionManager - **DECLARES_PROPERTY** -> gui.wgcg.states.IConnectionManager.loginName (Runtime property descriptor)
- gui.wgcg.states.IConnectionManager - **DECLARES_METHOD** -> gui.wgcg.states.IConnectionManager.disconnect (Runtime class dictionary)
- gui.wgcg.states.IConnectionManager - **DECLARES_METHOD** -> gui.wgcg.states.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- gui.wgcg.states.IConnectionManager - **DECLARES_PROPERTY** -> gui.wgcg.states.IConnectionManager.url (Runtime property descriptor)
- gui.wgcg.states.IConnectionManager - **DECLARES_METHOD** -> gui.wgcg.states.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- gui.wgcg.states.IConnectionManager - **DECLARES_PROPERTY** -> gui.wgcg.states.IConnectionManager.lastLoginName (Runtime property descriptor)
- gui.wgcg.states.IConnectionManager - **DECLARES_PROPERTY** -> gui.wgcg.states.IConnectionManager.availableHosts (Runtime property descriptor)
- gui.wgcg.states.IConnectionManager - **DECLARES_METHOD** -> gui.wgcg.states.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- gui.wgcg.states.IConnectionManager - **DECLARES_PROPERTY** -> gui.wgcg.states.IConnectionManager.databaseID (Runtime property descriptor)
- gui.wgcg.states.IConnectionManager - **DECLARES_METHOD** -> gui.wgcg.states.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- gui.wgcg.states.IConnectionManager - **DECLARES_PROPERTY** -> gui.wgcg.states.IConnectionManager.peripheryID (Runtime property descriptor)
- gui.wgcg.states.IConnectionManager - **DECLARES_METHOD** -> gui.wgcg.states.IConnectionManager.isStandalone (Runtime class dictionary)
- gui.wgcg.states.AvailableState - **INHERITS** -> gui.wgcg.states._WebState (Runtime class __bases__)
- gui.wgcg.states.AvailableState - **DECLARES_METHOD** -> gui.wgcg.states.AvailableState._AvailableState__doLogOut (Runtime class dictionary)
- gui.wgcg.states.AvailableState - **DECLARES_METHOD** -> gui.wgcg.states.AvailableState._getNextState (Runtime class dictionary)
- gui.wgcg.states.AvailableState - **DECLARES_METHOD** -> gui.wgcg.states.AvailableState.clanSync (Runtime class dictionary)
- gui.wgcg.states.AvailableState - **DECLARES_METHOD** -> gui.wgcg.states.AvailableState.isLoggedOn (Runtime class dictionary)
- gui.wgcg.states.AvailableState - **DECLARES_METHOD** -> gui.wgcg.states.AvailableState.logout (Runtime class dictionary)
- gui.wgcg.states.AvailableState - **DECLARES_METHOD** -> gui.wgcg.states.AvailableState.loginAsync (Runtime class dictionary)
- gui.wgcg.states.AvailableState - **DECLARES_METHOD** -> gui.wgcg.states.AvailableState.isAvailable (Runtime class dictionary)
- gui.wgcg.states.AvailableState - **DECLARES_METHOD** -> gui.wgcg.states.AvailableState._AvailableState__doLogin (Runtime class dictionary)
- gui.wgcg.states.AvailableState - **DECLARES_METHOD** -> gui.wgcg.states.AvailableState.getLimits (Runtime class dictionary)
- gui.wgcg.states.AvailableState - **DECLARES_METHOD** -> gui.wgcg.states.AvailableState._AvailableState__processWaitingRequests (Runtime class dictionary)
- gui.wgcg.states.AvailableState - **DECLARES_METHOD** -> gui.wgcg.states.AvailableState.init (Runtime class dictionary)
- gui.wgcg.states.AvailableState - **DECLARES_METHOD** -> gui.wgcg.states.AvailableState._sendRequest (Runtime class dictionary)
- gui.wgcg.states.AvailableState - **DECLARES_METHOD** -> gui.wgcg.states.AvailableState.login (Runtime class dictionary)
- gui.wgcg.states.AvailableState - **DECLARES_METHOD** -> gui.wgcg.states.AvailableState.getAccessTokenData (Runtime class dictionary)
- gui.wgcg.states.ResponseCodes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.wgcg.states.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.wgcg.states.CONST_CONTAINER - **DECLARES_METHOD** -> gui.wgcg.states.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.wgcg.states.CONST_CONTAINER - **DECLARES_METHOD** -> gui.wgcg.states.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.wgcg.states.CONST_CONTAINER - **DECLARES_METHOD** -> gui.wgcg.states.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.wgcg.states.CONST_CONTAINER - **DECLARES_METHOD** -> gui.wgcg.states.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.wgcg.states.CONST_CONTAINER - **DECLARES_METHOD** -> gui.wgcg.states.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.wgcg.states.CONST_CONTAINER - **DECLARES_METHOD** -> gui.wgcg.states.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.wgcg.states - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.wgcg.states.AccessTokenData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.wgcg.states.AccessTokenData - **DECLARES_PROPERTY** -> gui.wgcg.states.AccessTokenData.accessToken (Runtime property descriptor)
- gui.wgcg.states.AccessTokenData - **DECLARES_METHOD** -> gui.wgcg.states.AccessTokenData._make (Runtime class dictionary)
- gui.wgcg.states.AccessTokenData - **DECLARES_METHOD** -> gui.wgcg.states.AccessTokenData._replace (Runtime class dictionary)
- gui.wgcg.states.AccessTokenData - **DECLARES_PROPERTY** -> gui.wgcg.states.AccessTokenData.expiresAt (Runtime property descriptor)
- gui.wgcg.states.AccessTokenData - **DECLARES_METHOD** -> gui.wgcg.states.AccessTokenData._asdict (Runtime class dictionary)
- gui.wgcg.states.WebRequestDataType - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.wgcg.states._State - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.wgcg.states._State - **DECLARES_METHOD** -> gui.wgcg.states._State.invalidate (Runtime class dictionary)
- gui.wgcg.states._State - **DECLARES_METHOD** -> gui.wgcg.states._State._getNextState (Runtime class dictionary)
- gui.wgcg.states._State - **DECLARES_METHOD** -> gui.wgcg.states._State.update (Runtime class dictionary)
- gui.wgcg.states._State - **DECLARES_METHOD** -> gui.wgcg.states._State.compare (Runtime class dictionary)
- gui.wgcg.states._State - **DECLARES_METHOD** -> gui.wgcg.states._State.isLoggedOn (Runtime class dictionary)
- gui.wgcg.states._State - **DECLARES_METHOD** -> gui.wgcg.states._State.fini (Runtime class dictionary)
- gui.wgcg.states._State - **DECLARES_METHOD** -> gui.wgcg.states._State.logout (Runtime class dictionary)
- gui.wgcg.states._State - **DECLARES_METHOD** -> gui.wgcg.states._State.loginAsync (Runtime class dictionary)
- gui.wgcg.states._State - **DECLARES_METHOD** -> gui.wgcg.states._State.sendRequest (Runtime class dictionary)
- gui.wgcg.states._State - **DECLARES_METHOD** -> gui.wgcg.states._State.isAvailable (Runtime class dictionary)
- gui.wgcg.states._State - **DECLARES_METHOD** -> gui.wgcg.states._State._changeState (Runtime class dictionary)
- gui.wgcg.states._State - **DECLARES_METHOD** -> gui.wgcg.states._State.getLimits (Runtime class dictionary)
- gui.wgcg.states._State - **DECLARES_METHOD** -> gui.wgcg.states._State.getWebRequester (Runtime class dictionary)
- gui.wgcg.states._State - **DECLARES_METHOD** -> gui.wgcg.states._State.init (Runtime class dictionary)
- gui.wgcg.states._State - **DECLARES_METHOD** -> gui.wgcg.states._State._makeErrorResponse (Runtime class dictionary)
- gui.wgcg.states._State - **DECLARES_METHOD** -> gui.wgcg.states._State.getStateID (Runtime class dictionary)
- gui.wgcg.states._State - **DECLARES_METHOD** -> gui.wgcg.states._State.login (Runtime class dictionary)
- gui.wgcg.states._State - **DECLARES_METHOD** -> gui.wgcg.states._State.getAccessTokenData (Runtime class dictionary)
- gui.wgcg.states.UndefinedState - **INHERITS** -> gui.wgcg.states._State (Runtime class __bases__)
- gui.wgcg.states.UndefinedState - **DECLARES_METHOD** -> gui.wgcg.states.UndefinedState._getNextState (Runtime class dictionary)
- gui.wgcg.states.LogOutCtx - **INHERITS** -> gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.wgcg.states.LogOutCtx - **DECLARES_METHOD** -> gui.wgcg.states.LogOutCtx.getRequestType (Runtime class dictionary)
- gui.wgcg.states - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.wgcg.states.LOGIN_STATE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.wgcg.states.LOGIN_STATE - **DECLARES_METHOD** -> gui.wgcg.states.LOGIN_STATE.canDoLogin (Runtime class dictionary)
- gui.wgcg.states.WgcgRequestResponse - **INHERITS** -> gui.shared.utils.requesters.abstract.Response (Runtime class __bases__)
- gui.wgcg.states.WgcgRequestResponse - **DECLARES_METHOD** -> gui.wgcg.states.WgcgRequestResponse.isSuccess (Runtime class dictionary)
- gui.wgcg.states.WgcgRequestResponse - **DECLARES_METHOD** -> gui.wgcg.states.WgcgRequestResponse.getHeaderByKey (Runtime class dictionary)
- gui.wgcg.states.WgcgRequestResponse - **DECLARES_METHOD** -> gui.wgcg.states.WgcgRequestResponse.getDataByKey (Runtime class dictionary)
- gui.wgcg.states.WgcgRequestResponse - **DECLARES_METHOD** -> gui.wgcg.states.WgcgRequestResponse.mergeData (Runtime class dictionary)
- gui.wgcg.states.WgcgRequestResponse - **DECLARES_METHOD** -> gui.wgcg.states.WgcgRequestResponse.getCode (Runtime class dictionary)
- gui.wgcg.states.WgcgRequestResponse - **DECLARES_METHOD** -> gui.wgcg.states.WgcgRequestResponse.clone (Runtime class dictionary)
- gui.wgcg.states.DefaultAccountClanLimits - **INHERITS** -> gui.clans.restrictions.BaseAccountClanLimits (Runtime class __bases__)
- gui.wgcg.states.WebControllerStates - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.wgcg.states - **EXPOSES_RUNTIME_INSTANCE** -> gui.wgcg.factory.WebFactory (Instance found in module global namespace)
- gui.wgcg.states.UnavailableState - **INHERITS** -> gui.wgcg.states._WebState (Runtime class __bases__)
- gui.wgcg.states.UnavailableState - **DECLARES_METHOD** -> gui.wgcg.states.UnavailableState.invalidate (Runtime class dictionary)
- gui.wgcg.states.UnavailableState - **DECLARES_METHOD** -> gui.wgcg.states.UnavailableState._cancelPingCB (Runtime class dictionary)
- gui.wgcg.states.UnavailableState - **DECLARES_METHOD** -> gui.wgcg.states.UnavailableState._schedulePingCB (Runtime class dictionary)
- gui.wgcg.states.UnavailableState - **DECLARES_METHOD** -> gui.wgcg.states.UnavailableState._ping (Runtime class dictionary)
- gui.wgcg.states.UnavailableState - **DECLARES_METHOD** -> gui.wgcg.states.UnavailableState.fini (Runtime class dictionary)
- gui.wgcg.states.UnavailableState - **DECLARES_METHOD** -> gui.wgcg.states.UnavailableState._sendRequest (Runtime class dictionary)