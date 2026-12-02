# connection_mgr

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/connection_mgr
- **Objects:** 82
- **Updated:** 2026-12-02 10:58:49

## Objects

### connection_mgr

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/connection_mgr.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "AUTO_LOGIN_QUERY_URL", 
    "BigWorld", 
    "CONNECTION_METHOD", 
    "ConnectionData", 
    "ConnectionManager", 
    "Event", 
    "EventManager", 
    "IConnectionManager", 
    "INVALID_TOKEN2_EXPIRED", 
    "LOGIN_STATUS", 
    "LOG_DEBUG", 
    "LOG_NOTE", 
    "LOG_WARNING", 
    "ResMgr", 
    "SafeEvent", 
    "_MAX_RECONNECTION_TIMEOUT", 
    "_MIN_RECONNECTION_TIMEOUT", 
    "_RECONNECTION_TIMEOUT_INCREMENT", 
    "absolute_import", 
    "constants", 
    "g_playerEvents", 
    "g_preDefinedHosts", 
    "getClientLanguage", 
    "hashlib", 
    "isValidClientVersion", 
    "json", 
    "nextTick", 
    "pwd_token", 
    "uniprof"
  ]
}

**Additional Topics:** Networking and Protocols

### connection_mgr.AUTO_LOGIN_QUERY_URL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

auto.login.app:0000

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Networking and Protocols

### connection_mgr.CONNECTION_METHOD

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "BASIC", 
    "TOKEN", 
    "TOKEN2"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Networking and Protocols

### connection_mgr.ConnectionData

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

**Additional Topics:** Networking and Protocols

### connection_mgr.ConnectionManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "_ConnectionManager__connect", 
    "_ConnectionManager__getRetryConnectionPeriod", 
    "_ConnectionManager__processKick", 
    "_ConnectionManager__processQueue", 
    "_ConnectionManager__reconnect", 
    "_ConnectionManager__serverResponseHandler", 
    "_ConnectionManager__setConnectionData", 
    "_ConnectionManager__setHostData", 
    "_ConnectionManager__setHostDataAndConnect", 
    "_ConnectionManager__swtichToToken2", 
    "_ConnectionManager__tryConnect", 
    "areaID", 
    "availableHosts", 
    "checkClientServerVersions", 
    "connectionMethod", 
    "databaseID", 
    "disconnect", 
    "fini", 
    "initiateConnection", 
    "isAvailablePeriphery", 
    "isConnected", 
    "isDisconnected", 
    "isStandalone", 
    "lastLoginName", 
    "lastSessionID", 
    "loginName", 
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
    "skeletons.connection_mgr.IConnectionManager"
  ]
}

**Additional Topics:** Networking and Protocols

### connection_mgr.ConnectionManager._ConnectionManager__connect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "connection_mgr.ConnectionManager"
}

**Additional Topics:** Networking and Protocols

### connection_mgr.ConnectionManager._ConnectionManager__getRetryConnectionPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "connection_mgr.ConnectionManager"
}

**Additional Topics:** Networking and Protocols

### connection_mgr.ConnectionManager._ConnectionManager__processKick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "connection_mgr.ConnectionManager"
}

**Additional Topics:** Networking and Protocols, Platform and System Integration

### connection_mgr.ConnectionManager._ConnectionManager__processQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "connection_mgr.ConnectionManager"
}

**Additional Topics:** Matchmaker and Matchmaking, Networking and Protocols, Platform and System Integration

### connection_mgr.ConnectionManager._ConnectionManager__reconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "connection_mgr.ConnectionManager"
}

**Additional Topics:** Networking and Protocols

### connection_mgr.ConnectionManager._ConnectionManager__serverResponseHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "connection_mgr.ConnectionManager"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Networking and Protocols

### connection_mgr.ConnectionManager._ConnectionManager__setConnectionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, password)

**Attributes and Metadata (JSON):**

{
  "owner_class": "connection_mgr.ConnectionManager"
}

**Additional Topics:** Networking and Protocols

### connection_mgr.ConnectionManager._ConnectionManager__setHostData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, predefinedHost)

**Attributes and Metadata (JSON):**

{
  "owner_class": "connection_mgr.ConnectionManager"
}

**Additional Topics:** Networking and Protocols

### connection_mgr.ConnectionManager._ConnectionManager__setHostDataAndConnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, predefinedHost)

**Attributes and Metadata (JSON):**

{
  "owner_class": "connection_mgr.ConnectionManager"
}

**Additional Topics:** Networking and Protocols

### connection_mgr.ConnectionManager._ConnectionManager__swtichToToken2

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token2)

**Attributes and Metadata (JSON):**

{
  "owner_class": "connection_mgr.ConnectionManager"
}

**Additional Topics:** Networking and Protocols

### connection_mgr.ConnectionManager._ConnectionManager__tryConnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "connection_mgr.ConnectionManager"
}

**Additional Topics:** Networking and Protocols

### connection_mgr.ConnectionManager.areaID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "connection_mgr.ConnectionManager"
}

**Additional Topics:** Networking and Protocols

### connection_mgr.ConnectionManager.availableHosts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "connection_mgr.ConnectionManager"
}

**Additional Topics:** Networking and Protocols

### connection_mgr.ConnectionManager.checkClientServerVersions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientVersion, serverVersion)

**Attributes and Metadata (JSON):**

{
  "owner_class": "connection_mgr.ConnectionManager"
}

**Additional Topics:** Client-Server Communication, Networking and Protocols

### connection_mgr.ConnectionManager.connectionMethod

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "connection_mgr.ConnectionManager"
}

**Additional Topics:** Networking and Protocols

### connection_mgr.ConnectionManager.databaseID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "connection_mgr.ConnectionManager"
}

**Additional Topics:** Networking and Protocols

### connection_mgr.ConnectionManager.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "connection_mgr.ConnectionManager"
}

**Additional Topics:** Networking and Protocols

### connection_mgr.ConnectionManager.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "connection_mgr.ConnectionManager"
}

**Additional Topics:** Networking and Protocols

### connection_mgr.ConnectionManager.initiateConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, password, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "connection_mgr.ConnectionManager"
}

**Additional Topics:** Networking and Protocols

### connection_mgr.ConnectionManager.isAvailablePeriphery

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "connection_mgr.ConnectionManager"
}

**Additional Topics:** Networking and Protocols

### connection_mgr.ConnectionManager.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "connection_mgr.ConnectionManager"
}

**Additional Topics:** Networking and Protocols

### connection_mgr.ConnectionManager.isDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "connection_mgr.ConnectionManager"
}

**Additional Topics:** Networking and Protocols

### connection_mgr.ConnectionManager.isStandalone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "connection_mgr.ConnectionManager"
}

**Additional Topics:** Networking and Protocols

### connection_mgr.ConnectionManager.lastLoginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "connection_mgr.ConnectionManager"
}

**Additional Topics:** Networking and Protocols

### connection_mgr.ConnectionManager.lastSessionID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "connection_mgr.ConnectionManager"
}

**Additional Topics:** Networking and Protocols

### connection_mgr.ConnectionManager.loginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "connection_mgr.ConnectionManager"
}

**Additional Topics:** Networking and Protocols

### connection_mgr.ConnectionManager.peripheryID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "connection_mgr.ConnectionManager"
}

**Additional Topics:** Networking and Protocols

### connection_mgr.ConnectionManager.peripheryRoutingGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "connection_mgr.ConnectionManager"
}

**Additional Topics:** Networking and Protocols

### connection_mgr.ConnectionManager.serverUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "connection_mgr.ConnectionManager"
}

**Additional Topics:** Client-Server Communication, Networking and Protocols

### connection_mgr.ConnectionManager.serverUserNameShort

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "connection_mgr.ConnectionManager"
}

**Additional Topics:** Client-Server Communication, Networking and Protocols, Graphics and Rendering

### connection_mgr.ConnectionManager.setKickedFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "connection_mgr.ConnectionManager"
}

**Additional Topics:** Client-Server Communication, Networking and Protocols

### connection_mgr.ConnectionManager.setLastLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, email)

**Attributes and Metadata (JSON):**

{
  "owner_class": "connection_mgr.ConnectionManager"
}

**Additional Topics:** Networking and Protocols

### connection_mgr.ConnectionManager.setPeripheryRoutingGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routingGroup, availableHosts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "connection_mgr.ConnectionManager"
}

**Additional Topics:** Networking and Protocols

### connection_mgr.ConnectionManager.stopRetryConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "connection_mgr.ConnectionManager"
}

**Additional Topics:** Networking and Protocols

### connection_mgr.ConnectionManager.url

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "connection_mgr.ConnectionManager"
}

**Additional Topics:** Networking and Protocols

### connection_mgr.Event

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

**Additional Topics:** Events and Handlers, Networking and Protocols

### connection_mgr.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "connection_mgr.Event"
}

**Additional Topics:** Events and Handlers, Networking and Protocols

### connection_mgr.EventManager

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

**Additional Topics:** Events and Handlers, Networking and Protocols

### connection_mgr.EventManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "connection_mgr.EventManager"
}

**Additional Topics:** Events and Handlers, Networking and Protocols

### connection_mgr.EventManager.hasAnyListener

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "connection_mgr.EventManager"
}

**Additional Topics:** Events and Handlers, Networking and Protocols

### connection_mgr.EventManager.register

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "connection_mgr.EventManager"
}

**Additional Topics:** Events and Handlers, Networking and Protocols

### connection_mgr.IConnectionManager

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

**Additional Topics:** Networking and Protocols

### connection_mgr.IConnectionManager.areaID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "connection_mgr.IConnectionManager"
}

**Additional Topics:** Networking and Protocols

### connection_mgr.IConnectionManager.availableHosts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "connection_mgr.IConnectionManager"
}

**Additional Topics:** Networking and Protocols

### connection_mgr.IConnectionManager.checkClientServerVersions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientVersion, serverVersion)

**Attributes and Metadata (JSON):**

{
  "owner_class": "connection_mgr.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Networking and Protocols

### connection_mgr.IConnectionManager.connectionMethod

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "connection_mgr.IConnectionManager"
}

**Additional Topics:** Networking and Protocols

### connection_mgr.IConnectionManager.databaseID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "connection_mgr.IConnectionManager"
}

**Additional Topics:** Networking and Protocols

### connection_mgr.IConnectionManager.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "connection_mgr.IConnectionManager"
}

**Additional Topics:** Networking and Protocols

### connection_mgr.IConnectionManager.initiateConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, password, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "connection_mgr.IConnectionManager"
}

**Additional Topics:** Networking and Protocols

### connection_mgr.IConnectionManager.isAvailablePeriphery

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "connection_mgr.IConnectionManager"
}

**Additional Topics:** Networking and Protocols

### connection_mgr.IConnectionManager.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "connection_mgr.IConnectionManager"
}

**Additional Topics:** Networking and Protocols

### connection_mgr.IConnectionManager.isDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "connection_mgr.IConnectionManager"
}

**Additional Topics:** Networking and Protocols

### connection_mgr.IConnectionManager.isStandalone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "connection_mgr.IConnectionManager"
}

**Additional Topics:** Networking and Protocols

### connection_mgr.IConnectionManager.lastLoginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "connection_mgr.IConnectionManager"
}

**Additional Topics:** Networking and Protocols

### connection_mgr.IConnectionManager.loginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "connection_mgr.IConnectionManager"
}

**Additional Topics:** Networking and Protocols

### connection_mgr.IConnectionManager.peripheryID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "connection_mgr.IConnectionManager"
}

**Additional Topics:** Networking and Protocols

### connection_mgr.IConnectionManager.peripheryRoutingGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "connection_mgr.IConnectionManager"
}

**Additional Topics:** Networking and Protocols

### connection_mgr.IConnectionManager.serverUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "connection_mgr.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Networking and Protocols

### connection_mgr.IConnectionManager.serverUserNameShort

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "connection_mgr.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Networking and Protocols, Graphics and Rendering

### connection_mgr.IConnectionManager.setKickedFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "connection_mgr.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Networking and Protocols

### connection_mgr.IConnectionManager.setLastLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, email)

**Attributes and Metadata (JSON):**

{
  "owner_class": "connection_mgr.IConnectionManager"
}

**Additional Topics:** Networking and Protocols

### connection_mgr.IConnectionManager.setPeripheryRoutingGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routingGroup, availableHosts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "connection_mgr.IConnectionManager"
}

**Additional Topics:** Networking and Protocols

### connection_mgr.IConnectionManager.stopRetryConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "connection_mgr.IConnectionManager"
}

**Additional Topics:** Networking and Protocols

### connection_mgr.IConnectionManager.url

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "connection_mgr.IConnectionManager"
}

**Additional Topics:** Networking and Protocols

### connection_mgr.LOGIN_STATUS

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

**Additional Topics:** Networking and Protocols

### connection_mgr.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics, Networking and Protocols

### connection_mgr.LOG_NOTE

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Networking and Protocols

### connection_mgr.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics, Networking and Protocols

### connection_mgr.SafeEvent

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

**Additional Topics:** Events and Handlers, Networking and Protocols

### connection_mgr._MAX_RECONNECTION_TIMEOUT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

20

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Networking and Protocols, Timers and Scheduling

### connection_mgr._MIN_RECONNECTION_TIMEOUT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Networking and Protocols, Timers and Scheduling

### connection_mgr._RECONNECTION_TIMEOUT_INCREMENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Networking and Protocols, Timers and Scheduling

### connection_mgr.g_playerEvents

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

**Additional Topics:** Events and Handlers, Networking and Protocols

### connection_mgr.g_preDefinedHosts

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

**Additional Topics:** Networking and Protocols

### connection_mgr.getClientLanguage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Localization and Text, Networking and Protocols

### connection_mgr.isValidClientVersion

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (clientVersion, serverVersion)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Networking and Protocols

### connection_mgr.nextTick

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Networking and Protocols, Timers and Scheduling

## Relationships

- connection_mgr - **EXPOSES_RUNTIME_INSTANCE** -> predefined_hosts._PreDefinedHostList (Instance found in module global namespace)
- connection_mgr.ConnectionManager - **INHERITS** -> skeletons.connection_mgr.IConnectionManager (Runtime class __bases__)
- connection_mgr.ConnectionManager - **DECLARES_PROPERTY** -> connection_mgr.ConnectionManager.lastSessionID (Runtime property descriptor)
- connection_mgr.ConnectionManager - **DECLARES_PROPERTY** -> connection_mgr.ConnectionManager.availableHosts (Runtime property descriptor)
- connection_mgr.ConnectionManager - **DECLARES_PROPERTY** -> connection_mgr.ConnectionManager.databaseID (Runtime property descriptor)
- connection_mgr.ConnectionManager - **DECLARES_METHOD** -> connection_mgr.ConnectionManager.isConnected (Runtime class dictionary)
- connection_mgr.ConnectionManager - **DECLARES_METHOD** -> connection_mgr.ConnectionManager._ConnectionManager__tryConnect (Runtime class dictionary)
- connection_mgr.ConnectionManager - **DECLARES_METHOD** -> connection_mgr.ConnectionManager.fini (Runtime class dictionary)
- connection_mgr.ConnectionManager - **DECLARES_METHOD** -> connection_mgr.ConnectionManager._ConnectionManager__swtichToToken2 (Runtime class dictionary)
- connection_mgr.ConnectionManager - **DECLARES_METHOD** -> connection_mgr.ConnectionManager.setLastLogin (Runtime class dictionary)
- connection_mgr.ConnectionManager - **DECLARES_PROPERTY** -> connection_mgr.ConnectionManager.connectionMethod (Runtime property descriptor)
- connection_mgr.ConnectionManager - **DECLARES_METHOD** -> connection_mgr.ConnectionManager._ConnectionManager__reconnect (Runtime class dictionary)
- connection_mgr.ConnectionManager - **DECLARES_PROPERTY** -> connection_mgr.ConnectionManager.serverUserNameShort (Runtime property descriptor)
- connection_mgr.ConnectionManager - **DECLARES_METHOD** -> connection_mgr.ConnectionManager._ConnectionManager__processKick (Runtime class dictionary)
- connection_mgr.ConnectionManager - **DECLARES_METHOD** -> connection_mgr.ConnectionManager.isDisconnected (Runtime class dictionary)
- connection_mgr.ConnectionManager - **DECLARES_PROPERTY** -> connection_mgr.ConnectionManager.loginName (Runtime property descriptor)
- connection_mgr.ConnectionManager - **DECLARES_METHOD** -> connection_mgr.ConnectionManager.disconnect (Runtime class dictionary)
- connection_mgr.ConnectionManager - **DECLARES_PROPERTY** -> connection_mgr.ConnectionManager.lastLoginName (Runtime property descriptor)
- connection_mgr.ConnectionManager - **DECLARES_METHOD** -> connection_mgr.ConnectionManager.checkClientServerVersions (Runtime class dictionary)
- connection_mgr.ConnectionManager - **DECLARES_METHOD** -> connection_mgr.ConnectionManager._ConnectionManager__setHostData (Runtime class dictionary)
- connection_mgr.ConnectionManager - **DECLARES_METHOD** -> connection_mgr.ConnectionManager.setKickedFromServer (Runtime class dictionary)
- connection_mgr.ConnectionManager - **DECLARES_METHOD** -> connection_mgr.ConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- connection_mgr.ConnectionManager - **DECLARES_METHOD** -> connection_mgr.ConnectionManager.initiateConnection (Runtime class dictionary)
- connection_mgr.ConnectionManager - **DECLARES_METHOD** -> connection_mgr.ConnectionManager._ConnectionManager__connect (Runtime class dictionary)
- connection_mgr.ConnectionManager - **DECLARES_METHOD** -> connection_mgr.ConnectionManager._ConnectionManager__setConnectionData (Runtime class dictionary)
- connection_mgr.ConnectionManager - **DECLARES_METHOD** -> connection_mgr.ConnectionManager._ConnectionManager__setHostDataAndConnect (Runtime class dictionary)
- connection_mgr.ConnectionManager - **DECLARES_METHOD** -> connection_mgr.ConnectionManager.stopRetryConnection (Runtime class dictionary)
- connection_mgr.ConnectionManager - **DECLARES_PROPERTY** -> connection_mgr.ConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- connection_mgr.ConnectionManager - **DECLARES_PROPERTY** -> connection_mgr.ConnectionManager.areaID (Runtime property descriptor)
- connection_mgr.ConnectionManager - **DECLARES_PROPERTY** -> connection_mgr.ConnectionManager.url (Runtime property descriptor)
- connection_mgr.ConnectionManager - **DECLARES_METHOD** -> connection_mgr.ConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- connection_mgr.ConnectionManager - **DECLARES_PROPERTY** -> connection_mgr.ConnectionManager.serverUserName (Runtime property descriptor)
- connection_mgr.ConnectionManager - **DECLARES_PROPERTY** -> connection_mgr.ConnectionManager.peripheryID (Runtime property descriptor)
- connection_mgr.ConnectionManager - **DECLARES_METHOD** -> connection_mgr.ConnectionManager.isStandalone (Runtime class dictionary)
- connection_mgr.ConnectionManager - **DECLARES_METHOD** -> connection_mgr.ConnectionManager._ConnectionManager__getRetryConnectionPeriod (Runtime class dictionary)
- connection_mgr.ConnectionManager - **DECLARES_METHOD** -> connection_mgr.ConnectionManager._ConnectionManager__processQueue (Runtime class dictionary)
- connection_mgr.ConnectionManager - **DECLARES_METHOD** -> connection_mgr.ConnectionManager._ConnectionManager__serverResponseHandler (Runtime class dictionary)
- connection_mgr.CONNECTION_METHOD - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- connection_mgr - **IMPORTS** -> pwd_token (Runtime module namespace reference)
- connection_mgr.SafeEvent - **INHERITS** -> Event.Event (Runtime class __bases__)
- connection_mgr.IConnectionManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- connection_mgr.IConnectionManager - **DECLARES_METHOD** -> connection_mgr.IConnectionManager.initiateConnection (Runtime class dictionary)
- connection_mgr.IConnectionManager - **DECLARES_METHOD** -> connection_mgr.IConnectionManager.isConnected (Runtime class dictionary)
- connection_mgr.IConnectionManager - **DECLARES_PROPERTY** -> connection_mgr.IConnectionManager.serverUserName (Runtime property descriptor)
- connection_mgr.IConnectionManager - **DECLARES_METHOD** -> connection_mgr.IConnectionManager.setLastLogin (Runtime class dictionary)
- connection_mgr.IConnectionManager - **DECLARES_PROPERTY** -> connection_mgr.IConnectionManager.connectionMethod (Runtime property descriptor)
- connection_mgr.IConnectionManager - **DECLARES_METHOD** -> connection_mgr.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- connection_mgr.IConnectionManager - **DECLARES_PROPERTY** -> connection_mgr.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- connection_mgr.IConnectionManager - **DECLARES_PROPERTY** -> connection_mgr.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- connection_mgr.IConnectionManager - **DECLARES_METHOD** -> connection_mgr.IConnectionManager.isDisconnected (Runtime class dictionary)
- connection_mgr.IConnectionManager - **DECLARES_PROPERTY** -> connection_mgr.IConnectionManager.areaID (Runtime property descriptor)
- connection_mgr.IConnectionManager - **DECLARES_PROPERTY** -> connection_mgr.IConnectionManager.loginName (Runtime property descriptor)
- connection_mgr.IConnectionManager - **DECLARES_METHOD** -> connection_mgr.IConnectionManager.disconnect (Runtime class dictionary)
- connection_mgr.IConnectionManager - **DECLARES_METHOD** -> connection_mgr.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- connection_mgr.IConnectionManager - **DECLARES_PROPERTY** -> connection_mgr.IConnectionManager.url (Runtime property descriptor)
- connection_mgr.IConnectionManager - **DECLARES_METHOD** -> connection_mgr.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- connection_mgr.IConnectionManager - **DECLARES_PROPERTY** -> connection_mgr.IConnectionManager.lastLoginName (Runtime property descriptor)
- connection_mgr.IConnectionManager - **DECLARES_PROPERTY** -> connection_mgr.IConnectionManager.availableHosts (Runtime property descriptor)
- connection_mgr.IConnectionManager - **DECLARES_METHOD** -> connection_mgr.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- connection_mgr.IConnectionManager - **DECLARES_PROPERTY** -> connection_mgr.IConnectionManager.databaseID (Runtime property descriptor)
- connection_mgr.IConnectionManager - **DECLARES_METHOD** -> connection_mgr.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- connection_mgr.IConnectionManager - **DECLARES_PROPERTY** -> connection_mgr.IConnectionManager.peripheryID (Runtime property descriptor)
- connection_mgr.IConnectionManager - **DECLARES_METHOD** -> connection_mgr.IConnectionManager.isStandalone (Runtime class dictionary)
- connection_mgr - **IMPORTS** -> hashlib (Runtime module namespace reference)
- connection_mgr - **IMPORTS** -> helpers.uniprof (Runtime module namespace reference)
- connection_mgr.ConnectionData - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- connection_mgr.LOGIN_STATUS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- connection_mgr - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- connection_mgr.EventManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- connection_mgr.EventManager - **DECLARES_PROPERTY** -> connection_mgr.EventManager.hasAnyListener (Runtime property descriptor)
- connection_mgr.EventManager - **DECLARES_METHOD** -> connection_mgr.EventManager.clear (Runtime class dictionary)
- connection_mgr.EventManager - **DECLARES_METHOD** -> connection_mgr.EventManager.register (Runtime class dictionary)
- connection_mgr - **IMPORTS** -> json (Runtime module namespace reference)
- connection_mgr - **IMPORTS** -> constants (Runtime module namespace reference)
- connection_mgr - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- connection_mgr - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- connection_mgr.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- connection_mgr.Event - **DECLARES_METHOD** -> connection_mgr.Event.clear (Runtime class dictionary)