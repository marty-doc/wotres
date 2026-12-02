# gui.login.social_networks.WebBridge

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.login.social_networks.WebBridge
- **Objects:** 59
- **Updated:** 2026-12-02 11:14:29

## Objects

### gui.login.social_networks.WebBridge

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/login/social_networks/WebBridge.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "BigWorld", 
    "EncryptingThreadedDataServer", 
    "Event", 
    "GUI_SETTINGS", 
    "HAS_DEV_RESOURCES", 
    "IConnectionManager", 
    "ThreadedDataServer", 
    "Waiting", 
    "WebBridge", 
    "_STATUS", 
    "base64compat", 
    "dependency", 
    "getLanguageCode", 
    "quote_plus", 
    "socket", 
    "urlencode"
  ]
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.WebBridge.EncryptingThreadedDataServer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "SocketServer.ThreadingMixIn", 
    "gui.login.social_networks.DataServer.EncryptingDataServer"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.WebBridge.Event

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

**Additional Topics:** Events and Handlers, User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.WebBridge.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.WebBridge.Event"
}

**Additional Topics:** Events and Handlers, User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.WebBridge.GUI_SETTINGS

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

**Additional Topics:** User Interface, Networking and Protocols, Resources and Configuration, Social Features and Communication

### gui.login.social_networks.WebBridge.HAS_DEV_RESOURCES

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Resources and Configuration, User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.WebBridge.IConnectionManager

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

**Additional Topics:** Networking and Protocols, User Interface, Social Features and Communication

### gui.login.social_networks.WebBridge.IConnectionManager.areaID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.login.social_networks.WebBridge.IConnectionManager"
}

**Additional Topics:** Networking and Protocols, User Interface, Social Features and Communication

### gui.login.social_networks.WebBridge.IConnectionManager.availableHosts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.login.social_networks.WebBridge.IConnectionManager"
}

**Additional Topics:** Networking and Protocols, User Interface, Social Features and Communication

### gui.login.social_networks.WebBridge.IConnectionManager.checkClientServerVersions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientVersion, serverVersion)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.WebBridge.IConnectionManager"
}

**Additional Topics:** Client-Server Communication, Networking and Protocols, User Interface, Social Features and Communication

### gui.login.social_networks.WebBridge.IConnectionManager.connectionMethod

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.login.social_networks.WebBridge.IConnectionManager"
}

**Additional Topics:** Networking and Protocols, User Interface, Social Features and Communication

### gui.login.social_networks.WebBridge.IConnectionManager.databaseID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.login.social_networks.WebBridge.IConnectionManager"
}

**Additional Topics:** Networking and Protocols, User Interface, Social Features and Communication

### gui.login.social_networks.WebBridge.IConnectionManager.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.WebBridge.IConnectionManager"
}

**Additional Topics:** Networking and Protocols, User Interface, Social Features and Communication

### gui.login.social_networks.WebBridge.IConnectionManager.initiateConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, password, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.WebBridge.IConnectionManager"
}

**Additional Topics:** Networking and Protocols, User Interface, Social Features and Communication

### gui.login.social_networks.WebBridge.IConnectionManager.isAvailablePeriphery

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.WebBridge.IConnectionManager"
}

**Additional Topics:** Networking and Protocols, User Interface, Social Features and Communication

### gui.login.social_networks.WebBridge.IConnectionManager.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.WebBridge.IConnectionManager"
}

**Additional Topics:** Networking and Protocols, User Interface, Social Features and Communication

### gui.login.social_networks.WebBridge.IConnectionManager.isDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.WebBridge.IConnectionManager"
}

**Additional Topics:** Networking and Protocols, User Interface, Social Features and Communication

### gui.login.social_networks.WebBridge.IConnectionManager.isStandalone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.WebBridge.IConnectionManager"
}

**Additional Topics:** Networking and Protocols, User Interface, Social Features and Communication

### gui.login.social_networks.WebBridge.IConnectionManager.lastLoginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.login.social_networks.WebBridge.IConnectionManager"
}

**Additional Topics:** Networking and Protocols, User Interface, Social Features and Communication

### gui.login.social_networks.WebBridge.IConnectionManager.loginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.login.social_networks.WebBridge.IConnectionManager"
}

**Additional Topics:** Networking and Protocols, User Interface, Social Features and Communication

### gui.login.social_networks.WebBridge.IConnectionManager.peripheryID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.login.social_networks.WebBridge.IConnectionManager"
}

**Additional Topics:** Networking and Protocols, User Interface, Social Features and Communication

### gui.login.social_networks.WebBridge.IConnectionManager.peripheryRoutingGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.login.social_networks.WebBridge.IConnectionManager"
}

**Additional Topics:** Networking and Protocols, User Interface, Social Features and Communication

### gui.login.social_networks.WebBridge.IConnectionManager.serverUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.login.social_networks.WebBridge.IConnectionManager"
}

**Additional Topics:** Networking and Protocols, Client-Server Communication, User Interface, Social Features and Communication

### gui.login.social_networks.WebBridge.IConnectionManager.serverUserNameShort

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.login.social_networks.WebBridge.IConnectionManager"
}

**Additional Topics:** Networking and Protocols, Client-Server Communication, User Interface, Graphics and Rendering

### gui.login.social_networks.WebBridge.IConnectionManager.setKickedFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.WebBridge.IConnectionManager"
}

**Additional Topics:** Networking and Protocols, Client-Server Communication, User Interface, Social Features and Communication

### gui.login.social_networks.WebBridge.IConnectionManager.setLastLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, email)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.WebBridge.IConnectionManager"
}

**Additional Topics:** Networking and Protocols, User Interface, Social Features and Communication

### gui.login.social_networks.WebBridge.IConnectionManager.setPeripheryRoutingGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routingGroup, availableHosts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.WebBridge.IConnectionManager"
}

**Additional Topics:** Networking and Protocols, User Interface, Social Features and Communication

### gui.login.social_networks.WebBridge.IConnectionManager.stopRetryConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.WebBridge.IConnectionManager"
}

**Additional Topics:** Networking and Protocols, User Interface, Social Features and Communication

### gui.login.social_networks.WebBridge.IConnectionManager.url

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.login.social_networks.WebBridge.IConnectionManager"
}

**Additional Topics:** Networking and Protocols, User Interface, Social Features and Communication

### gui.login.social_networks.WebBridge.ThreadedDataServer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "SocketServer.ThreadingMixIn", 
    "gui.login.social_networks.DataServer.DataServer"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.WebBridge.Waiting

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_Waiting__appLoader", 
    "_Waiting__getWaiting", 
    "cancelCallback", 
    "close", 
    "getSuspendedWaiting", 
    "getWaiting", 
    "getWaitingView", 
    "hide", 
    "isOpened", 
    "isResumeLocked", 
    "isSuspended", 
    "isVisible", 
    "resume", 
    "rollback", 
    "show", 
    "snapshort", 
    "suspend"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.WebBridge.Waiting._Waiting__getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.WebBridge.Waiting"
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.WebBridge.Waiting.cancelCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.WebBridge.Waiting"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Networking and Protocols

### gui.login.social_networks.WebBridge.Waiting.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.WebBridge.Waiting"
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.WebBridge.Waiting.getSuspendedWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.WebBridge.Waiting"
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.WebBridge.Waiting.getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.WebBridge.Waiting"
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.WebBridge.Waiting.getWaitingView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, overlapsUI)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.WebBridge.Waiting"
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.WebBridge.Waiting.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.WebBridge.Waiting"
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.WebBridge.Waiting.isOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.WebBridge.Waiting"
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.WebBridge.Waiting.isResumeLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.WebBridge.Waiting"
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.WebBridge.Waiting.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.WebBridge.Waiting"
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.WebBridge.Waiting.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.WebBridge.Waiting"
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.WebBridge.Waiting.resume

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.WebBridge.Waiting"
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.WebBridge.Waiting.rollback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.WebBridge.Waiting"
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.WebBridge.Waiting.show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.WebBridge.Waiting"
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.WebBridge.Waiting.snapshort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.WebBridge.Waiting"
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.WebBridge.Waiting.suspend

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.WebBridge.Waiting"
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.WebBridge.WebBridge

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_WebBridge__finiDataServer", 
    "_WebBridge__getWgniBaseURL", 
    "_WebBridge__getWgniParams", 
    "_WebBridge__initDataServer", 
    "_WebBridge__onDataServerReceivedData", 
    "connectionMgr", 
    "fini", 
    "initiateLogin"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.WebBridge.WebBridge._WebBridge__finiDataServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.WebBridge.WebBridge"
}

**Additional Topics:** Client-Server Communication, User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.WebBridge.WebBridge._WebBridge__getWgniBaseURL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (isRegistration=False)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.WebBridge.WebBridge"
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.WebBridge.WebBridge._WebBridge__getWgniParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isExternal, isRegistration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.WebBridge.WebBridge"
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.WebBridge.WebBridge._WebBridge__initDataServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enableEncryption)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.WebBridge.WebBridge"
}

**Additional Topics:** Client-Server Communication, User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.WebBridge.WebBridge._WebBridge__onDataServerReceivedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token, spaID, socialNetwork)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.WebBridge.WebBridge"
}

**Additional Topics:** Client-Server Communication, User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.WebBridge.WebBridge.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.WebBridge.WebBridge"
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.WebBridge.WebBridge.initiateLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, loginParams, isExternal, isRegistration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.login.social_networks.WebBridge.WebBridge"
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.WebBridge._STATUS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "HTTP_SERVER_ERROR", 
    "OK", 
    "WEB_BROWSER_ERROR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.WebBridge.getLanguageCode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Localization and Text, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.WebBridge.quote_plus

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

### gui.login.social_networks.WebBridge.urlencode

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Networking and Protocols, Social Features and Communication

## Relationships

- gui.login.social_networks.WebBridge - **IMPORTS** -> socket (Runtime module namespace reference)
- gui.login.social_networks.WebBridge - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.login.social_networks.WebBridge.WebBridge - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.login.social_networks.WebBridge.WebBridge - **DECLARES_METHOD** -> gui.login.social_networks.WebBridge.WebBridge._WebBridge__onDataServerReceivedData (Runtime class dictionary)
- gui.login.social_networks.WebBridge.WebBridge - **DECLARES_METHOD** -> gui.login.social_networks.WebBridge.WebBridge._WebBridge__finiDataServer (Runtime class dictionary)
- gui.login.social_networks.WebBridge.WebBridge - **DECLARES_METHOD** -> gui.login.social_networks.WebBridge.WebBridge.fini (Runtime class dictionary)
- gui.login.social_networks.WebBridge.WebBridge - **DECLARES_METHOD** -> gui.login.social_networks.WebBridge.WebBridge._WebBridge__initDataServer (Runtime class dictionary)
- gui.login.social_networks.WebBridge.WebBridge - **DECLARES_METHOD** -> gui.login.social_networks.WebBridge.WebBridge.initiateLogin (Runtime class dictionary)
- gui.login.social_networks.WebBridge.WebBridge - **DECLARES_METHOD** -> gui.login.social_networks.WebBridge.WebBridge._WebBridge__getWgniBaseURL (Runtime class dictionary)
- gui.login.social_networks.WebBridge.WebBridge - **DECLARES_METHOD** -> gui.login.social_networks.WebBridge.WebBridge._WebBridge__getWgniParams (Runtime class dictionary)
- gui.login.social_networks.WebBridge - **EXPOSES_RUNTIME_INSTANCE** -> gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.login.social_networks.WebBridge - **IMPORTS** -> py2to3.compat.base64compat (Runtime module namespace reference)
- gui.login.social_networks.WebBridge.ThreadedDataServer - **INHERITS** -> SocketServer.ThreadingMixIn (Runtime class __bases__)
- gui.login.social_networks.WebBridge.ThreadedDataServer - **INHERITS** -> gui.login.social_networks.DataServer.DataServer (Runtime class __bases__)
- gui.login.social_networks.WebBridge.Waiting - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.login.social_networks.WebBridge.Waiting - **DECLARES_METHOD** -> gui.login.social_networks.WebBridge.Waiting.cancelCallback (Runtime class dictionary)
- gui.login.social_networks.WebBridge.Waiting - **DECLARES_METHOD** -> gui.login.social_networks.WebBridge.Waiting.isOpened (Runtime class dictionary)
- gui.login.social_networks.WebBridge.Waiting - **DECLARES_METHOD** -> gui.login.social_networks.WebBridge.Waiting.rollback (Runtime class dictionary)
- gui.login.social_networks.WebBridge.Waiting - **DECLARES_METHOD** -> gui.login.social_networks.WebBridge.Waiting.show (Runtime class dictionary)
- gui.login.social_networks.WebBridge.Waiting - **DECLARES_METHOD** -> gui.login.social_networks.WebBridge.Waiting.isResumeLocked (Runtime class dictionary)
- gui.login.social_networks.WebBridge.Waiting - **DECLARES_METHOD** -> gui.login.social_networks.WebBridge.Waiting.snapshort (Runtime class dictionary)
- gui.login.social_networks.WebBridge.Waiting - **DECLARES_METHOD** -> gui.login.social_networks.WebBridge.Waiting.close (Runtime class dictionary)
- gui.login.social_networks.WebBridge.Waiting - **DECLARES_METHOD** -> gui.login.social_networks.WebBridge.Waiting.hide (Runtime class dictionary)
- gui.login.social_networks.WebBridge.Waiting - **DECLARES_METHOD** -> gui.login.social_networks.WebBridge.Waiting.getSuspendedWaiting (Runtime class dictionary)
- gui.login.social_networks.WebBridge.Waiting - **DECLARES_METHOD** -> gui.login.social_networks.WebBridge.Waiting.resume (Runtime class dictionary)
- gui.login.social_networks.WebBridge.Waiting - **DECLARES_METHOD** -> gui.login.social_networks.WebBridge.Waiting.isSuspended (Runtime class dictionary)
- gui.login.social_networks.WebBridge.Waiting - **DECLARES_METHOD** -> gui.login.social_networks.WebBridge.Waiting.isVisible (Runtime class dictionary)
- gui.login.social_networks.WebBridge.Waiting - **DECLARES_METHOD** -> gui.login.social_networks.WebBridge.Waiting.suspend (Runtime class dictionary)
- gui.login.social_networks.WebBridge.Waiting - **DECLARES_METHOD** -> gui.login.social_networks.WebBridge.Waiting.getWaiting (Runtime class dictionary)
- gui.login.social_networks.WebBridge.Waiting - **DECLARES_METHOD** -> gui.login.social_networks.WebBridge.Waiting.getWaitingView (Runtime class dictionary)
- gui.login.social_networks.WebBridge.Waiting - **DECLARES_METHOD** -> gui.login.social_networks.WebBridge.Waiting._Waiting__getWaiting (Runtime class dictionary)
- gui.login.social_networks.WebBridge.EncryptingThreadedDataServer - **INHERITS** -> SocketServer.ThreadingMixIn (Runtime class __bases__)
- gui.login.social_networks.WebBridge.EncryptingThreadedDataServer - **INHERITS** -> gui.login.social_networks.DataServer.EncryptingDataServer (Runtime class __bases__)
- gui.login.social_networks.WebBridge._STATUS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.login.social_networks.WebBridge.IConnectionManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.login.social_networks.WebBridge.IConnectionManager - **DECLARES_METHOD** -> gui.login.social_networks.WebBridge.IConnectionManager.initiateConnection (Runtime class dictionary)
- gui.login.social_networks.WebBridge.IConnectionManager - **DECLARES_METHOD** -> gui.login.social_networks.WebBridge.IConnectionManager.isConnected (Runtime class dictionary)
- gui.login.social_networks.WebBridge.IConnectionManager - **DECLARES_PROPERTY** -> gui.login.social_networks.WebBridge.IConnectionManager.serverUserName (Runtime property descriptor)
- gui.login.social_networks.WebBridge.IConnectionManager - **DECLARES_METHOD** -> gui.login.social_networks.WebBridge.IConnectionManager.setLastLogin (Runtime class dictionary)
- gui.login.social_networks.WebBridge.IConnectionManager - **DECLARES_PROPERTY** -> gui.login.social_networks.WebBridge.IConnectionManager.connectionMethod (Runtime property descriptor)
- gui.login.social_networks.WebBridge.IConnectionManager - **DECLARES_METHOD** -> gui.login.social_networks.WebBridge.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- gui.login.social_networks.WebBridge.IConnectionManager - **DECLARES_PROPERTY** -> gui.login.social_networks.WebBridge.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- gui.login.social_networks.WebBridge.IConnectionManager - **DECLARES_PROPERTY** -> gui.login.social_networks.WebBridge.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- gui.login.social_networks.WebBridge.IConnectionManager - **DECLARES_METHOD** -> gui.login.social_networks.WebBridge.IConnectionManager.isDisconnected (Runtime class dictionary)
- gui.login.social_networks.WebBridge.IConnectionManager - **DECLARES_PROPERTY** -> gui.login.social_networks.WebBridge.IConnectionManager.areaID (Runtime property descriptor)
- gui.login.social_networks.WebBridge.IConnectionManager - **DECLARES_PROPERTY** -> gui.login.social_networks.WebBridge.IConnectionManager.loginName (Runtime property descriptor)
- gui.login.social_networks.WebBridge.IConnectionManager - **DECLARES_METHOD** -> gui.login.social_networks.WebBridge.IConnectionManager.disconnect (Runtime class dictionary)
- gui.login.social_networks.WebBridge.IConnectionManager - **DECLARES_METHOD** -> gui.login.social_networks.WebBridge.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- gui.login.social_networks.WebBridge.IConnectionManager - **DECLARES_PROPERTY** -> gui.login.social_networks.WebBridge.IConnectionManager.url (Runtime property descriptor)
- gui.login.social_networks.WebBridge.IConnectionManager - **DECLARES_METHOD** -> gui.login.social_networks.WebBridge.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- gui.login.social_networks.WebBridge.IConnectionManager - **DECLARES_PROPERTY** -> gui.login.social_networks.WebBridge.IConnectionManager.lastLoginName (Runtime property descriptor)
- gui.login.social_networks.WebBridge.IConnectionManager - **DECLARES_PROPERTY** -> gui.login.social_networks.WebBridge.IConnectionManager.availableHosts (Runtime property descriptor)
- gui.login.social_networks.WebBridge.IConnectionManager - **DECLARES_METHOD** -> gui.login.social_networks.WebBridge.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- gui.login.social_networks.WebBridge.IConnectionManager - **DECLARES_PROPERTY** -> gui.login.social_networks.WebBridge.IConnectionManager.databaseID (Runtime property descriptor)
- gui.login.social_networks.WebBridge.IConnectionManager - **DECLARES_METHOD** -> gui.login.social_networks.WebBridge.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- gui.login.social_networks.WebBridge.IConnectionManager - **DECLARES_PROPERTY** -> gui.login.social_networks.WebBridge.IConnectionManager.peripheryID (Runtime property descriptor)
- gui.login.social_networks.WebBridge.IConnectionManager - **DECLARES_METHOD** -> gui.login.social_networks.WebBridge.IConnectionManager.isStandalone (Runtime class dictionary)
- gui.login.social_networks.WebBridge.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- gui.login.social_networks.WebBridge.Event - **DECLARES_METHOD** -> gui.login.social_networks.WebBridge.Event.clear (Runtime class dictionary)
- gui.login.social_networks.WebBridge - **IMPORTS** -> BigWorld (Runtime module namespace reference)