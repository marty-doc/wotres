# gui.platform.base.controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.platform.base.controller
- **Objects:** 38
- **Updated:** 2026-12-02 11:14:52

## Objects

### gui.platform.base.controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/platform/base/controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "AsyncReturn", 
    "IConnectionManager", 
    "IPlatformRequestController", 
    "PlatformRequestController", 
    "PlatformRequester", 
    "REQUEST_TIMEOUT", 
    "dependency", 
    "logger", 
    "typing", 
    "wg_async"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.base.controller.AsyncReturn

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Platform and System Integration

### gui.platform.base.controller.IConnectionManager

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

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Platform and System Integration

### gui.platform.base.controller.IConnectionManager.areaID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.base.controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Platform and System Integration

### gui.platform.base.controller.IConnectionManager.availableHosts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.base.controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Platform and System Integration

### gui.platform.base.controller.IConnectionManager.checkClientServerVersions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientVersion, serverVersion)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.controller.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Networking and Protocols

### gui.platform.base.controller.IConnectionManager.connectionMethod

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.base.controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Platform and System Integration

### gui.platform.base.controller.IConnectionManager.databaseID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.base.controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Platform and System Integration

### gui.platform.base.controller.IConnectionManager.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Platform and System Integration

### gui.platform.base.controller.IConnectionManager.initiateConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, password, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Platform and System Integration

### gui.platform.base.controller.IConnectionManager.isAvailablePeriphery

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Platform and System Integration

### gui.platform.base.controller.IConnectionManager.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Platform and System Integration

### gui.platform.base.controller.IConnectionManager.isDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Platform and System Integration

### gui.platform.base.controller.IConnectionManager.isStandalone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Platform and System Integration

### gui.platform.base.controller.IConnectionManager.lastLoginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.base.controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Platform and System Integration

### gui.platform.base.controller.IConnectionManager.loginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.base.controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Platform and System Integration

### gui.platform.base.controller.IConnectionManager.peripheryID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.base.controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Platform and System Integration

### gui.platform.base.controller.IConnectionManager.peripheryRoutingGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.base.controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Platform and System Integration

### gui.platform.base.controller.IConnectionManager.serverUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.base.controller.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Networking and Protocols

### gui.platform.base.controller.IConnectionManager.serverUserNameShort

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.base.controller.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Networking and Protocols

### gui.platform.base.controller.IConnectionManager.setKickedFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.controller.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Networking and Protocols

### gui.platform.base.controller.IConnectionManager.setLastLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, email)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Platform and System Integration

### gui.platform.base.controller.IConnectionManager.setPeripheryRoutingGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routingGroup, availableHosts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Platform and System Integration

### gui.platform.base.controller.IConnectionManager.stopRetryConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Platform and System Integration

### gui.platform.base.controller.IConnectionManager.url

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.base.controller.IConnectionManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Networking and Protocols, Platform and System Integration

### gui.platform.base.controller.IPlatformRequestController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "fini", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.base.controller.IPlatformRequestController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.controller.IPlatformRequestController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.base.controller.IPlatformRequestController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.controller.IPlatformRequestController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.base.controller.PlatformRequestController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_request", 
    "_start", 
    "_stop", 
    "connectionMgr", 
    "fini", 
    "init"
  ], 
  "bases": [
    "skeletons.gui.platform.controller.IPlatformRequestController"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.base.controller.PlatformRequestController._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.controller.PlatformRequestController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.base.controller.PlatformRequestController._start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.controller.PlatformRequestController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.base.controller.PlatformRequestController._stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.controller.PlatformRequestController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.base.controller.PlatformRequestController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.controller.PlatformRequestController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.base.controller.PlatformRequestController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.controller.PlatformRequestController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.base.controller.PlatformRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "clear", 
    "request"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.base.controller.PlatformRequester.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.controller.PlatformRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.base.controller.PlatformRequester.request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.platform.base.controller.PlatformRequester"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### gui.platform.base.controller.REQUEST_TIMEOUT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

30.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

## Relationships

- gui.platform.base.controller.PlatformRequester - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.platform.base.controller.PlatformRequester - **DECLARES_METHOD** -> gui.platform.base.controller.PlatformRequester.clear (Runtime class dictionary)
- gui.platform.base.controller.PlatformRequester - **DECLARES_METHOD** -> gui.platform.base.controller.PlatformRequester.request (Runtime class dictionary)
- gui.platform.base.controller.AsyncReturn - **INHERITS** -> exceptions.StopIteration (Runtime class __bases__)
- gui.platform.base.controller.IPlatformRequestController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.platform.base.controller.IPlatformRequestController - **DECLARES_METHOD** -> gui.platform.base.controller.IPlatformRequestController.fini (Runtime class dictionary)
- gui.platform.base.controller.IPlatformRequestController - **DECLARES_METHOD** -> gui.platform.base.controller.IPlatformRequestController.init (Runtime class dictionary)
- gui.platform.base.controller - **IMPORTS** -> wg_async (Runtime module namespace reference)
- gui.platform.base.controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.platform.base.controller.PlatformRequestController - **INHERITS** -> skeletons.gui.platform.controller.IPlatformRequestController (Runtime class __bases__)
- gui.platform.base.controller.PlatformRequestController - **DECLARES_METHOD** -> gui.platform.base.controller.PlatformRequestController._request (Runtime class dictionary)
- gui.platform.base.controller.PlatformRequestController - **DECLARES_METHOD** -> gui.platform.base.controller.PlatformRequestController._stop (Runtime class dictionary)
- gui.platform.base.controller.PlatformRequestController - **DECLARES_METHOD** -> gui.platform.base.controller.PlatformRequestController.fini (Runtime class dictionary)
- gui.platform.base.controller.PlatformRequestController - **DECLARES_METHOD** -> gui.platform.base.controller.PlatformRequestController.init (Runtime class dictionary)
- gui.platform.base.controller.PlatformRequestController - **DECLARES_METHOD** -> gui.platform.base.controller.PlatformRequestController._start (Runtime class dictionary)
- gui.platform.base.controller - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.platform.base.controller - **IMPORTS** -> gui.platform.base.logger (Runtime module namespace reference)
- gui.platform.base.controller.IConnectionManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.platform.base.controller.IConnectionManager - **DECLARES_METHOD** -> gui.platform.base.controller.IConnectionManager.initiateConnection (Runtime class dictionary)
- gui.platform.base.controller.IConnectionManager - **DECLARES_METHOD** -> gui.platform.base.controller.IConnectionManager.isConnected (Runtime class dictionary)
- gui.platform.base.controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.platform.base.controller.IConnectionManager.serverUserName (Runtime property descriptor)
- gui.platform.base.controller.IConnectionManager - **DECLARES_METHOD** -> gui.platform.base.controller.IConnectionManager.setLastLogin (Runtime class dictionary)
- gui.platform.base.controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.platform.base.controller.IConnectionManager.connectionMethod (Runtime property descriptor)
- gui.platform.base.controller.IConnectionManager - **DECLARES_METHOD** -> gui.platform.base.controller.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- gui.platform.base.controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.platform.base.controller.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- gui.platform.base.controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.platform.base.controller.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- gui.platform.base.controller.IConnectionManager - **DECLARES_METHOD** -> gui.platform.base.controller.IConnectionManager.isDisconnected (Runtime class dictionary)
- gui.platform.base.controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.platform.base.controller.IConnectionManager.areaID (Runtime property descriptor)
- gui.platform.base.controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.platform.base.controller.IConnectionManager.loginName (Runtime property descriptor)
- gui.platform.base.controller.IConnectionManager - **DECLARES_METHOD** -> gui.platform.base.controller.IConnectionManager.disconnect (Runtime class dictionary)
- gui.platform.base.controller.IConnectionManager - **DECLARES_METHOD** -> gui.platform.base.controller.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- gui.platform.base.controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.platform.base.controller.IConnectionManager.url (Runtime property descriptor)
- gui.platform.base.controller.IConnectionManager - **DECLARES_METHOD** -> gui.platform.base.controller.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- gui.platform.base.controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.platform.base.controller.IConnectionManager.lastLoginName (Runtime property descriptor)
- gui.platform.base.controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.platform.base.controller.IConnectionManager.availableHosts (Runtime property descriptor)
- gui.platform.base.controller.IConnectionManager - **DECLARES_METHOD** -> gui.platform.base.controller.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- gui.platform.base.controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.platform.base.controller.IConnectionManager.databaseID (Runtime property descriptor)
- gui.platform.base.controller.IConnectionManager - **DECLARES_METHOD** -> gui.platform.base.controller.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- gui.platform.base.controller.IConnectionManager - **DECLARES_PROPERTY** -> gui.platform.base.controller.IConnectionManager.peripheryID (Runtime property descriptor)
- gui.platform.base.controller.IConnectionManager - **DECLARES_METHOD** -> gui.platform.base.controller.IConnectionManager.isStandalone (Runtime class dictionary)