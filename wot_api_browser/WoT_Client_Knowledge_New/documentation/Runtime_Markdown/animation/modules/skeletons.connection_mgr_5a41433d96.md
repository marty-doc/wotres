# skeletons.connection_mgr

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Animation
- **Identifier:** REPL://module/skeletons.connection_mgr
- **Objects:** 27
- **Updated:** 2026-12-02 11:22:44

## Objects

### skeletons.connection_mgr

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/skeletons/connection_mgr.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "DisconnectReason", 
    "Event", 
    "IConnectionManager", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### skeletons.connection_mgr.DisconnectReason

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ERROR", 
    "EVENT", 
    "KICK", 
    "REQUEST", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### skeletons.connection_mgr.Event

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Networking and Protocols

### skeletons.connection_mgr.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.connection_mgr.Event"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Networking and Protocols

### skeletons.connection_mgr.IConnectionManager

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

### skeletons.connection_mgr.IConnectionManager.areaID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.connection_mgr.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### skeletons.connection_mgr.IConnectionManager.availableHosts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.connection_mgr.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### skeletons.connection_mgr.IConnectionManager.checkClientServerVersions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientVersion, serverVersion)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.connection_mgr.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Networking and Protocols

### skeletons.connection_mgr.IConnectionManager.connectionMethod

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.connection_mgr.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### skeletons.connection_mgr.IConnectionManager.databaseID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.connection_mgr.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### skeletons.connection_mgr.IConnectionManager.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.connection_mgr.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### skeletons.connection_mgr.IConnectionManager.initiateConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, password, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.connection_mgr.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### skeletons.connection_mgr.IConnectionManager.isAvailablePeriphery

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.connection_mgr.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### skeletons.connection_mgr.IConnectionManager.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.connection_mgr.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### skeletons.connection_mgr.IConnectionManager.isDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.connection_mgr.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### skeletons.connection_mgr.IConnectionManager.isStandalone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.connection_mgr.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### skeletons.connection_mgr.IConnectionManager.lastLoginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.connection_mgr.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### skeletons.connection_mgr.IConnectionManager.loginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.connection_mgr.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### skeletons.connection_mgr.IConnectionManager.peripheryID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.connection_mgr.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### skeletons.connection_mgr.IConnectionManager.peripheryRoutingGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.connection_mgr.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### skeletons.connection_mgr.IConnectionManager.serverUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.connection_mgr.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Networking and Protocols

### skeletons.connection_mgr.IConnectionManager.serverUserNameShort

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.connection_mgr.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Networking and Protocols, Graphics and Rendering

### skeletons.connection_mgr.IConnectionManager.setKickedFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.connection_mgr.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Networking and Protocols

### skeletons.connection_mgr.IConnectionManager.setLastLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, email)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.connection_mgr.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### skeletons.connection_mgr.IConnectionManager.setPeripheryRoutingGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routingGroup, availableHosts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.connection_mgr.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### skeletons.connection_mgr.IConnectionManager.stopRetryConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.connection_mgr.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

### skeletons.connection_mgr.IConnectionManager.url

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.connection_mgr.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, Networking and Protocols

## Relationships

- skeletons.connection_mgr.DisconnectReason - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- skeletons.connection_mgr.IConnectionManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- skeletons.connection_mgr.IConnectionManager - **DECLARES_METHOD** -> skeletons.connection_mgr.IConnectionManager.initiateConnection (Runtime class dictionary)
- skeletons.connection_mgr.IConnectionManager - **DECLARES_METHOD** -> skeletons.connection_mgr.IConnectionManager.isConnected (Runtime class dictionary)
- skeletons.connection_mgr.IConnectionManager - **DECLARES_PROPERTY** -> skeletons.connection_mgr.IConnectionManager.serverUserName (Runtime property descriptor)
- skeletons.connection_mgr.IConnectionManager - **DECLARES_METHOD** -> skeletons.connection_mgr.IConnectionManager.setLastLogin (Runtime class dictionary)
- skeletons.connection_mgr.IConnectionManager - **DECLARES_PROPERTY** -> skeletons.connection_mgr.IConnectionManager.connectionMethod (Runtime property descriptor)
- skeletons.connection_mgr.IConnectionManager - **DECLARES_METHOD** -> skeletons.connection_mgr.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- skeletons.connection_mgr.IConnectionManager - **DECLARES_PROPERTY** -> skeletons.connection_mgr.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- skeletons.connection_mgr.IConnectionManager - **DECLARES_PROPERTY** -> skeletons.connection_mgr.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- skeletons.connection_mgr.IConnectionManager - **DECLARES_METHOD** -> skeletons.connection_mgr.IConnectionManager.isDisconnected (Runtime class dictionary)
- skeletons.connection_mgr.IConnectionManager - **DECLARES_PROPERTY** -> skeletons.connection_mgr.IConnectionManager.areaID (Runtime property descriptor)
- skeletons.connection_mgr.IConnectionManager - **DECLARES_PROPERTY** -> skeletons.connection_mgr.IConnectionManager.loginName (Runtime property descriptor)
- skeletons.connection_mgr.IConnectionManager - **DECLARES_METHOD** -> skeletons.connection_mgr.IConnectionManager.disconnect (Runtime class dictionary)
- skeletons.connection_mgr.IConnectionManager - **DECLARES_METHOD** -> skeletons.connection_mgr.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- skeletons.connection_mgr.IConnectionManager - **DECLARES_PROPERTY** -> skeletons.connection_mgr.IConnectionManager.url (Runtime property descriptor)
- skeletons.connection_mgr.IConnectionManager - **DECLARES_METHOD** -> skeletons.connection_mgr.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- skeletons.connection_mgr.IConnectionManager - **DECLARES_PROPERTY** -> skeletons.connection_mgr.IConnectionManager.lastLoginName (Runtime property descriptor)
- skeletons.connection_mgr.IConnectionManager - **DECLARES_PROPERTY** -> skeletons.connection_mgr.IConnectionManager.availableHosts (Runtime property descriptor)
- skeletons.connection_mgr.IConnectionManager - **DECLARES_METHOD** -> skeletons.connection_mgr.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- skeletons.connection_mgr.IConnectionManager - **DECLARES_PROPERTY** -> skeletons.connection_mgr.IConnectionManager.databaseID (Runtime property descriptor)
- skeletons.connection_mgr.IConnectionManager - **DECLARES_METHOD** -> skeletons.connection_mgr.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- skeletons.connection_mgr.IConnectionManager - **DECLARES_PROPERTY** -> skeletons.connection_mgr.IConnectionManager.peripheryID (Runtime property descriptor)
- skeletons.connection_mgr.IConnectionManager - **DECLARES_METHOD** -> skeletons.connection_mgr.IConnectionManager.isStandalone (Runtime class dictionary)
- skeletons.connection_mgr.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- skeletons.connection_mgr.Event - **DECLARES_METHOD** -> skeletons.connection_mgr.Event.clear (Runtime class dictionary)