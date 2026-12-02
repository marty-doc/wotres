# gui.Scaleform.daapi.view.login.LoginQueue

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.login.LoginQueue
- **Objects:** 46
- **Updated:** 2026-12-02 11:02:39

## Objects

### gui.Scaleform.daapi.view.login.LoginQueue

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/login/LoginQueue.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ArgsEvent", 
    "EVENT_BUS_SCOPE", 
    "IConnectionManager", 
    "LoginEvent", 
    "LoginEventEx", 
    "LoginQueue", 
    "LoginQueueWindowMeta", 
    "absolute_import", 
    "dependency"
  ]
}

### gui.Scaleform.daapi.view.login.LoginQueue.ArgsEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "UPDATE_ARGS"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.Scaleform.daapi.view.login.LoginQueue.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager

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

### gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.areaID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager"
}

### gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.availableHosts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager"
}

### gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.checkClientServerVersions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientVersion, serverVersion)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager"
}

**Additional Topics:** Client-Server Communication

### gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.connectionMethod

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager"
}

### gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.databaseID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager"
}

### gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager"
}

### gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.initiateConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, password, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager"
}

### gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.isAvailablePeriphery

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager"
}

### gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager"
}

### gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.isDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager"
}

### gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.isStandalone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager"
}

### gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.lastLoginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager"
}

### gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.loginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager"
}

### gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.peripheryID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager"
}

### gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.peripheryRoutingGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager"
}

### gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.serverUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager"
}

### gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.serverUserNameShort

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager"
}

### gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.setKickedFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager"
}

### gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.setLastLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, email)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager"
}

### gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.setPeripheryRoutingGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routingGroup, availableHosts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager"
}

### gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.stopRetryConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager"
}

### gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.url

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager"
}

### gui.Scaleform.daapi.view.login.LoginQueue.LoginEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "CANCEL_LGN_QUEUE", 
    "CONNECTION_FAILED", 
    "DISCONNECTION_STARTED", 
    "LOGIN_VIEW_READY"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### gui.Scaleform.daapi.view.login.LoginQueue.LoginEventEx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "ON_LOGIN_QUEUE_CLOSED", 
    "SWITCH_LOGIN_QUEUE_TO_AUTO"
  ], 
  "bases": [
    "gui.shared.events.LoginEvent"
  ]
}

### gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_LoginQueue__onCancelLoginQueue", 
    "_LoginQueue__onUpdateArgs", 
    "_LoginQueue__updateData", 
    "_LoginQueue__updateTexts", 
    "_LoginQueue__windowClosing", 
    "_dispose", 
    "_populate", 
    "connectionMgr", 
    "onAutoLoginClick", 
    "onCancelClick", 
    "onWindowClose"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta.LoginQueueWindowMeta"
  ]
}

### gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue._LoginQueue__onCancelLoginQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue"
}

### gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue._LoginQueue__onUpdateArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue"
}

### gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue._LoginQueue__updateData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, title, message, cancelLabel, showAutoLoginBtn)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue"
}

### gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue._LoginQueue__updateTexts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue"
}

### gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue._LoginQueue__windowClosing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue"
}

### gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue"
}

### gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue"
}

### gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue.onAutoLoginClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue"
}

### gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue.onCancelClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue"
}

### gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue.onWindowClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue"
}

### gui.Scaleform.daapi.view.login.LoginQueue.LoginQueueWindowMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "as_setCancelLabelS", 
    "as_setMessageS", 
    "as_setTitleS", 
    "as_showAutoLoginBtnS", 
    "onAutoLoginClick", 
    "onCancelClick"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.login.LoginQueue.LoginQueueWindowMeta.as_setCancelLabelS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cancelLabel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginQueue.LoginQueueWindowMeta"
}

### gui.Scaleform.daapi.view.login.LoginQueue.LoginQueueWindowMeta.as_setMessageS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginQueue.LoginQueueWindowMeta"
}

### gui.Scaleform.daapi.view.login.LoginQueue.LoginQueueWindowMeta.as_setTitleS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, title)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginQueue.LoginQueueWindowMeta"
}

### gui.Scaleform.daapi.view.login.LoginQueue.LoginQueueWindowMeta.as_showAutoLoginBtnS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginQueue.LoginQueueWindowMeta"
}

### gui.Scaleform.daapi.view.login.LoginQueue.LoginQueueWindowMeta.onAutoLoginClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginQueue.LoginQueueWindowMeta"
}

### gui.Scaleform.daapi.view.login.LoginQueue.LoginQueueWindowMeta.onCancelClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.login.LoginQueue.LoginQueueWindowMeta"
}

## Relationships

- gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue - **INHERITS** -> gui.Scaleform.daapi.view.meta.LoginQueueWindowMeta.LoginQueueWindowMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue.onAutoLoginClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue._LoginQueue__onUpdateArgs (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue._LoginQueue__updateData (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue.onCancelClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue.onWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue._LoginQueue__windowClosing (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue._LoginQueue__updateTexts (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginQueue.LoginQueue._LoginQueue__onCancelLoginQueue (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginQueue.LoginEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.LoginQueue - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.login.LoginQueue.LoginEventEx - **INHERITS** -> gui.shared.events.LoginEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.LoginQueue.ArgsEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.LoginQueue.LoginQueueWindowMeta - **INHERITS** -> gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.LoginQueue.LoginQueueWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginQueue.LoginQueueWindowMeta.onAutoLoginClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginQueue.LoginQueueWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginQueue.LoginQueueWindowMeta.as_setCancelLabelS (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginQueue.LoginQueueWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginQueue.LoginQueueWindowMeta.as_setTitleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginQueue.LoginQueueWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginQueue.LoginQueueWindowMeta.as_showAutoLoginBtnS (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginQueue.LoginQueueWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginQueue.LoginQueueWindowMeta.onCancelClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginQueue.LoginQueueWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginQueue.LoginQueueWindowMeta.as_setMessageS (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.initiateConnection (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.isConnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.serverUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.setLastLogin (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.connectionMethod (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.isDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.areaID (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.loginName (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.disconnect (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.url (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.lastLoginName (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.availableHosts (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.databaseID (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.peripheryID (Runtime property descriptor)
- gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.login.LoginQueue.IConnectionManager.isStandalone (Runtime class dictionary)
- gui.Scaleform.daapi.view.login.LoginQueue.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)